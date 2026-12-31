#!/usr/bin/env python3
"""Generate index.json and routing tables from prompt frontmatter."""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]

CATEGORIES = {
    "improve": ("Improve", "Make one verified improvement in the target repo.",
                "Modes: default = one improvement plus at most one more; quick = one candidate; ambitious = aim well beyond the usual target; audit = read-only."),
    "review": ("Review", "Review architecture, reliability, agent interfaces, web pages in the browser, and changes before merging, or protect a critical flow.", ""),
    "agents": ("Agents", "Configure, coordinate, evaluate, and maintain agents and prompts.",
               "Read agent history only when the user provides or authorizes it."),
    "ops": ("Operations", "Diagnose CI failures, triage repository work, and audit access and agent environments.", ""),
    "research-and-design": ("Research and design", "Investigate technical questions, evaluate technologies, explain systems, or explore interfaces.", ""),
}
MODES = {
    "edit-or-audit": "local edits; audit = read-only",
    "read-only": "read-only",
    "gated": "read-only or draft; actions gated",
    "local-edit": "local drafts; further action gated",
    "standing": "standing instructions",
    "delegated": "delegated local edits",
}
FIELDS = ["id", "title", "category", "mode", "cost", "scope", "stacks", "symptoms", "keywords", "summary"]
LISTS = {"stacks", "symptoms", "keywords"}


def parse(text):
    """Parse the library's YAML subset: one key per line, JSON-compatible values."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ValueError("unterminated frontmatter") from None
    meta = {}
    for line in lines[1:end]:
        key, sep, value = line.partition(":")
        if not sep or not re.fullmatch(r"[a-z_]+", key):
            raise ValueError(f"invalid frontmatter line: {line}")
        if key in meta:
            raise ValueError(f"duplicate frontmatter key: {key}")
        try:
            meta[key] = json.loads(value.strip())
        except json.JSONDecodeError:
            raise ValueError(f"{key}: use a JSON-compatible YAML value") from None
    if list(meta) != FIELDS:
        raise ValueError("frontmatter fields must be, in order: " + ", ".join(FIELDS))
    for key in FIELDS:
        value = meta[key]
        if key in LISTS:
            if not isinstance(value, list) or not value or not all(isinstance(v, str) and v.strip() for v in value):
                raise ValueError(f"{key}: expected a nonempty list of strings")
            if len(set(value)) != len(value):
                raise ValueError(f"{key}: duplicate values")
        elif not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key}: expected a nonempty string")
    if meta["category"] not in CATEGORIES:
        raise ValueError(f"unknown category: {meta['category']}")
    if meta["mode"] not in MODES:
        raise ValueError(f"unknown mode: {meta['mode']}")
    if meta["cost"] not in {"low", "medium", "high"}:
        raise ValueError(f"unknown cost: {meta['cost']}")
    return meta, "\n".join(lines[end + 1:]).lstrip("\n") + "\n"


def dump(meta):
    return "---\n" + "\n".join(f"{k}: {json.dumps(meta[k], ensure_ascii=False)}" for k in FIELDS) + "\n---\n\n"


def load(root=ROOT):
    entries = []
    ids = set()
    for cat in CATEGORIES:
        paths = sorted((root / cat).glob("*.md"), key=lambda p: (p.stem != cat, p.name))
        for p in paths:
            if p.name == "README.md":
                continue
            rel = p.relative_to(root).as_posix()
            try:
                meta, _ = parse(p.read_text())
            except ValueError as e:
                raise ValueError(f"{rel}: {e}") from None
            if meta["category"] != cat or meta["id"] != rel[:-3]:
                raise ValueError(f"{rel}: id and category must match the file path")
            if meta["id"] in ids:
                raise ValueError(f"{rel}: duplicate id")
            ids.add(meta["id"])
            entries.append({**meta, "path": rel})
    return entries


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def replace_block(text, name, content):
    start, end = f"<!-- generated:{name}:start -->", f"<!-- generated:{name}:end -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if len(pattern.findall(text)) != 1:
        raise ValueError(f"expected one generated block: {name}")
    return pattern.sub(lambda _: f"{start}\n{content.rstrip()}\n{end}", text)


def outputs(root=ROOT):
    entries = load(root)
    index = {
        "version": 1,
        "repository": "aaronshaf/skills",
        "fallback": "improve/improve",
        "findings_schema": "schemas/findings.md",
        "modes": MODES,
        "prompts": entries,
    }
    result = {"index.json": json.dumps(index, ensure_ascii=False, indent=2) + "\n"}
    rows = ["| Symptom or goal | Prompt | Mode | Cost / scope |", "| --- | --- | --- | --- |"]
    for e in entries:
        rows.append(f"| {cell('; '.join(e['symptoms']))} | [{e['path']}]({e['path']}) | {MODES[e['mode']]} | {e['cost']}; {cell(e['scope'])} |")
    cats = [f"- [{c}/]({c}/README.md) — {v[1]}" for c, v in CATEGORIES.items()]
    root_text = (root / "README.md").read_text()
    root_text = replace_block(root_text, "router", "\n".join(rows))
    result["README.md"] = replace_block(root_text, "categories", "\n".join(cats))

    pointer = (root / "templates/AGENTS-pointer.md").read_text().strip()
    fence = chr(96) * 3
    result["README.md"] = replace_block(result["README.md"], "pointer", fence + "markdown\n" + pointer + "\n" + fence)

    for cat, (title, desc, extra) in CATEGORIES.items():
        hub = [f"# {title}", "", desc, "", "| Prompt | Purpose | Mode |", "| --- | --- | --- |"]
        for e in entries:
            if e["category"] == cat:
                name = Path(e["path"]).name
                hub.append(f"| [{name}]({name}) | {cell(e['summary'])} | {MODES[e['mode']]} |")
        if extra:
            hub += ["", extra]
        hub += ["", "[All prompts](../README.md)", ""]
        result[f"{cat}/README.md"] = "\n".join(hub)
    return result


def main():
    try:
        result = outputs()
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    for rel, content in result.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
    print(f"Generated index.json, root README, and {len(CATEGORIES)} category hubs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
