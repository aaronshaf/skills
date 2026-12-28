#!/usr/bin/env python3
"""Local validation and deterministic routing checks. No network or dependencies."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index

ROOT = build_index.ROOT

# Hashes keep private infrastructure names out of the repository.
PRIVATE_NAMES = {
    "2f873fa0a6af748837d12816162b063c8d62fdf44842cc561f291d24e381d86a",
    "30b2b2f9889c7aceab6b65c8a0cdc4648ce4563cbfb1bb2539b62b291a336541",
    "5982776464b2533a0bd175fd4ec4bdd5540a6552c50e0e7501a5109b709cf6c1",
    "d8c17a0d525081d4252f4130aa53a81f90cb64d5ab5836cac53bb4f7f54d6a18",
    "f9c81c3b42adb83514d25578ebd6af9729493dd2ad43fb3d55368d5f290cfce0",
}

PRIVACY = [
    ("private key", r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----"),
    ("access token", r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{20,}|tskey-[A-Za-z0-9-]{10,})"),
    ("credential assignment", r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token)\s*[:=]\s*['\"]?[A-Za-z0-9_/+.-]{12,}"),
    ("IP address", r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])"),
    ("private hostname", r"(?i)\b(?:[a-z0-9-]+\.)+(?:ts\.net|local|internal|lan)\b"),
    ("local or credential path", "(?:" + "|".join(["/" + "home/", "/" + "Users/", "/" + "workspace/", ("~" + "/") + r"\.(?:ssh|secrets)", re.escape(".ssh") + "/"]) + ")"),
    ("URL credentials", r"https?://[^/\s:@]+:[^/\s@]+@"),
]


def normalize(text):
    return " " + " ".join(re.findall(r"[a-z0-9+]+", text.lower())) + " "


def route(index, query, limit=3):
    q = normalize(query)
    scored = []
    for order, p in enumerate(index["prompts"]):
        score = 0
        for keyword in p["keywords"]:
            k = normalize(keyword)
            if k.strip() and k in q:
                score += 2 + len(k.split())
        for symptom in p["symptoms"]:
            if normalize(symptom) in q:
                score += 8
        if score:
            scored.append((-score, order, p["id"]))
    scored.sort()
    if not scored:
        return [index["fallback"]]
    best = -scored[0][0]
    return [pid for neg, _, pid in scored if -neg * 2 >= best][:limit]


def privacy_hits(text):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for label, pattern in PRIVACY:
            if re.search(pattern, line):
                hits.append((n, label))
        words = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", line.lower())
        parts = set(words)
        for word in words:
            parts.update(word.split("-"))
        if any(hashlib.sha256(w.encode()).hexdigest() in PRIVATE_NAMES for w in parts):
            hits.append((n, "private infrastructure name"))
    return hits


def repo_files(root):
    out = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root
    )
    return sorted({x for x in out.decode().split("\0") if x and ((root / x).exists() or (root / x).is_symlink())})


def slug(text):
    text = re.sub(r"[^\w\s-]", "", text.strip().lower())
    return re.sub(r"\s", "-", text)


def check(root):
    errors = []

    def err(path, message):
        errors.append(f"{path}: {message}")

    files = repo_files(root)
    texts = {}
    for rel in files:
        p = root / rel
        if p.is_symlink():
            target = p.resolve()
            if not target.exists() or not target.is_relative_to(root.resolve()):
                err(rel, "broken symlink or symlink outside repository")
            continue
        try:
            texts[rel] = p.read_text()
        except UnicodeDecodeError:
            err(rel, "unexpected binary file")
            continue
        for n, label in privacy_hits(texts[rel]):
            err(f"{rel}:{n}", f"possible {label}")
        if rel.startswith(".github/workflows/"):
            err(rel, "GitHub Actions workflows are not allowed; use local checks")

    try:
        entries = build_index.load(root)
        expected = build_index.outputs(root)
    except (ValueError, OSError) as e:
        err("frontmatter/index", str(e))
        return errors, {}

    for rel, content in expected.items():
        if texts.get(rel) != content:
            err(rel, "generated content is stale or missing; run python3 scripts/build_index.py")

    ids = {e["id"] for e in entries}
    paths = {e["path"] for e in entries}
    for rel, text in texts.items():
        p = Path(rel)
        if p.suffix != ".md":
            continue
        if len(p.parts) > 1 and p.parts[0] in build_index.CATEGORIES:
            if len(p.parts) != 2:
                err(rel, "prompts must be directly inside a category folder")
        elif p.name not in {"README.md"} and rel not in {
            "CREDITS.md", "schemas/findings.md", "templates/AGENTS-pointer.md", ".agents/skills/prompts-router/SKILL.md", ".agents/skills/web-design/SKILL.md"
        }:
            err(rel, "unexpected Markdown file; place prompts in a category")

        # Ignore fenced examples, which may contain template links.
        body = re.sub(r"(?ms)^```.*?^```\s*$", "", text)
        links = re.findall(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", body)
        refs = re.findall(r"(?m)^\s*\[[^\]]+\]:\s*(\S+)", body)
        for link in links + refs:
            link = link.strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", link):
                continue
            path, _, anchor = link.partition("#")
            dest = (root / p.parent / unquote(path)).resolve() if path else (root / p).resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                err(rel, f"broken internal link: {link}")
            elif anchor and dest.is_file() and dest.suffix == ".md":
                headings = re.findall(r"(?m)^#+\s+(.+?)\s*#*\s*$", dest.read_text())
                if unquote(anchor) not in {slug(h) for h in headings}:
                    err(rel, f"broken anchor: {link}")

        for match in re.findall(r"`((?:improve|review|agents|ops|research-and-design|codebase-improvement)/[a-z0-9-]+\.md)`", text):
            if not (root / match).exists():
                err(rel, f"broken prompt path: {match}")

    for cat in build_index.CATEGORIES:
        if not (root / cat / "README.md").is_file():
            err(cat, "missing category hub")

    root_readme = texts.get("README.md", "")
    for e in entries:
        rel = e["path"]
        text = texts[rel]
        _, body = build_index.parse(text)
        if not body.startswith(f"# {e['title']}\n"):
            err(rel, "heading must match frontmatter title")
        if f"]({rel})" not in root_readme:
            err(rel, "orphan: missing from root router")
        hub = texts.get(f"{e['category']}/README.md", "")
        if f"]({Path(rel).name})" not in hub:
            err(rel, "orphan: missing from category hub")
        if e["mode"] in {"read-only", "edit-or-audit", "gated"}:
            if "../schemas/findings.md" not in text:
                err(rel, "missing findings schema reference")

    for name in ("prompts-router", "web-design"):
        path = f".agents/skills/{name}/SKILL.md"
        skill = texts.get(path, "")
        if not re.match(rf"---\nname: {re.escape(name)}\ndescription: .+\n---\n", skill):
            err(path, "invalid skill frontmatter")
        link = root / ".claude/skills" / name
        if not link.is_symlink() or link.resolve() != (root / ".agents/skills" / name).resolve():
            err(f".claude/skills/{name}", f"expected symlink to .agents/skills/{name}")

    stats = {"files": len(files), "prompts": len(entries), "routing": 0}
    try:
        index = json.loads(texts.get("index.json", ""))
        cases = json.loads(texts.get("evals/routing-cases.json", ""))
        covered = set()
        for i, case in enumerate(cases, 1):
            query, want = case["query"], case["expected"]
            got = route(index, query)
            stats["routing"] += 1
            if want not in ids:
                err("evals/routing-cases.json", f"case {i}: unknown prompt {want}")
            if not got or got[0] != want:
                err("evals/routing-cases.json", f"case {i}: {query!r}: expected {want}, got {got}")
            else:
                covered.add(want)
        for missing in sorted(ids - covered):
            err(missing, "no passing routing eval selects this prompt")
        indexed = [p["path"] for p in index["prompts"]]
        if len(indexed) != len(set(indexed)) or set(indexed) != paths:
            err("index.json", "index does not match prompt files")
    except (ValueError, KeyError, TypeError) as e:
        err("routing evals", f"invalid or missing data: {e}")
    return errors, stats


def staged_check():
    """Validate exactly the staged snapshot, not unstaged working-tree changes."""
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        subprocess.run(["git", "init", "-q", str(dest)], check=True)
        entries = subprocess.check_output(["git", "ls-files", "-s", "-z"], cwd=ROOT).split(b"\0")
        for entry in entries:
            if not entry:
                continue
            info, name = entry.split(b"\t", 1)
            mode, oid, stage = info.decode().split()
            if stage != "0":
                print("error: unresolved merge conflict", file=sys.stderr)
                return 1
            rel = name.decode()
            p = dest / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            data = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=ROOT)
            if mode == "120000":
                p.symlink_to(data.decode())
            else:
                p.write_bytes(data)
        subprocess.run(["git", "add", "-A"], cwd=dest, check=True)
        return report(dest)


def report(root):
    errors, stats = check(root)
    if errors:
        for e in errors:
            print("error: " + e, file=sys.stderr)
        print(f"{len(errors)} check(s) failed.", file=sys.stderr)
        return 1
    print(f"OK: {stats['files']} files, {stats['prompts']} prompts, {stats['routing']} routing cases.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--staged", action="store_true", help="check the staged snapshot")
    group.add_argument("--route", metavar="QUERY", help="show prompts matching a symptom")
    args = ap.parse_args()
    if args.route is not None:
        index = json.loads((ROOT / "index.json").read_text())
        print("\n".join(route(index, args.route)))
        return 0
    if args.staged:
        return staged_check()
    return report(ROOT)


if __name__ == "__main__":
    sys.exit(main())
