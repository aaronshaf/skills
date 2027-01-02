# Agent prompts

Public library of reusable prompts and skills for coding, research, and operations agents. Machine-readable index: [index.json](index.json).

## Router

<!-- generated:router:start -->
| Symptom or goal | Prompt | Mode | Cost / scope |
| --- | --- | --- | --- |
| general improvement; where to start improving this repo | [improve/improve.md](improve/improve.md) | local edits; audit = read-only | medium; one module or flow |
| wrong results or crashes; recurring regressions | [improve/bugs.md](improve/bugs.md) | local edits; audit = read-only | medium; one bug |
| excess queries, memory, tokens, or network data; high CI or API spend | [improve/cost.md](improve/cost.md) | local edits; audit = read-only | medium; one operation |
| long agent instructions; repeated mistakes; stale documentation; agent is too cautious | [improve/guardrails.md](improve/guardrails.md) | local edits; audit = read-only | low; one rule set |
| duplicated or dead code; obsolete workarounds; agent clutter | [improve/simplify.md](improve/simplify.md) | local edits; audit = read-only | low; one module |
| slow runtime, builds, or CI; slow JavaScript tooling | [improve/speed.md](improve/speed.md) | local edits; audit = read-only | medium; one operation |
| weak, flaky, or redundant tests; outdated API mocks | [improve/tests.md](improve/tests.md) | local edits; audit = read-only | medium; one test area |
| agents misuse tools, CLIs, or MCP servers | [review/agent-interfaces.md](review/agent-interfaces.md) | read-only | medium; one tool set, CLI, or MCP server |
| large or unfamiliar codebase; architecture review; hard-to-navigate codebase | [review/architecture.md](review/architecture.md) | read-only | medium; one layer per approval |
| web app or page needs browser QA; tire-kick a web page | [review/chrome-devtools.md](review/chrome-devtools.md) | local edits; audit = read-only | medium; one page or user flow |
| critical user flow lacks protection | [review/critical-flows.md](review/critical-flows.md) | local edits; audit = read-only | high; one critical flow |
| pull request or diff needs a pre-merge risk review; GitHub Actions workflows need a security review | [review/merge-risk.md](review/merge-risk.md) | read-only | low; one diff or pull request |
| invalid states or race conditions; partial failures or unsafe deploys; silent errors or conflicting data | [review/reliability.md](review/reliability.md) | read-only | medium; one lens; up to 5 flows |
| add or merge prompts; audit unused skills | [agents/curate-prompts.md](agents/curate-prompts.md) | local edits; audit = read-only | low; up to 20 prompts or skills |
| agents need to make decisions like the maintainers; define project goals; test whether agents share our judgment; help decide between options; stress-test a plan before committing | [agents/decision-framework.md](agents/decision-framework.md) | read-only or draft; actions gated | medium; one project; up to 100 commits |
| agents repeatedly fail the same task | [agents/evals-from-history.md](agents/evals-from-history.md) | local drafts; further action gated | high; 3–5 eval cases |
| user wants work delegated to multiple agents; decide whether to use one agent or multiple agents; set up a coordinator for an ongoing responsibility | [agents/orchestrator.md](agents/orchestrator.md) | delegated local edits | high; up to 3 workers |
| agent instructions and skills are duplicated across repositories | [agents/shared-agent-home.md](agents/shared-agent-home.md) | read-only | medium; up to 10 named repos |
| agents waste compute or repeat tool calls | [agents/workflow-audit.md](agents/workflow-audit.md) | read-only | medium; up to 20 sessions |
| need standing coding instructions; report design decisions or visual progress; over-engineered fixes; building on Cloudflare | [agents/working-instructions.md](agents/working-instructions.md) | standing instructions | low; one coding task |
| agent development environment has accumulated clutter or exposed credentials; agent setup became unnecessary after a model upgrade | [ops/agent-environment-audit.md](ops/agent-environment-audit.md) | read-only or draft; actions gated | medium; one authorized environment |
| CI failed on main; need CI failure alerts | [ops/ci-failures.md](ops/ci-failures.md) | read-only or draft; actions gated | low; one workflow or run |
| network access may be too broad | [ops/network-access.md](ops/network-access.md) | read-only | low; one access policy |
| backlog of stale issues and pull requests | [ops/triage.md](ops/triage.md) | read-only or draft; actions gated | medium; up to 100 issues and PRs |
| design, build, or review a UI; write or modernize HTML, CSS, or client-side JS; custom T3 frontend | [research-and-design/design.md](research-and-design/design.md) | local drafts; further action gated | medium; one screen or frontend feature; up to 3 options |
| interview me before writing the PRD; help me figure out what I actually think; grill me on this plan | [research-and-design/elicit.md](research-and-design/elicit.md) | read-only or draft; actions gated | medium; one topic; one live conversation |
| considering adopting a library, framework, or tool | [research-and-design/evaluate-technology.md](research-and-design/evaluate-technology.md) | read-only or draft; actions gated | medium; one technology; one problem |
| need an explanation of how a subsystem works; help a person understand a pull request or code change | [research-and-design/explain-system.md](research-and-design/explain-system.md) | read-only or draft; actions gated | low; one subsystem |
| what should a student know at a given grade; plan a K-12 or homeschool curriculum sequence | [research-and-design/k12-subjects.md](research-and-design/k12-subjects.md) | read-only or draft; actions gated | low; one K-12 grade band and subject, or a homeschool plan |
| hard technical question needs evidence; decide whether to build a new feature; need recent community feedback or trends | [research-and-design/research.md](research-and-design/research.md) | read-only | medium; up to 8 searches |
| teach me a topic to mastery; quiz or drill me on a topic; help my kid learn a subject; create or adapt K-12 teaching materials; learn a concept quickly | [research-and-design/teach.md](research-and-design/teach.md) | read-only or draft; actions gated | low; one learning topic, learner, or set of teaching materials |
<!-- generated:router:end -->

## Use from another repository

Copy this into the target repo's `AGENTS.md`, or install the [router skill](.agents/skills/prompts-router/SKILL.md) and, for frontend work, the [web-design skill](.agents/skills/web-design/SKILL.md). The canonical snippet is [templates/AGENTS-pointer.md](templates/AGENTS-pointer.md).

<!-- generated:pointer:start -->
```markdown
## Improvement prompts

- When asked to review or improve this repo, use the public prompt library `aaronshaf/skills`, pinned to `<tag-or-commit>`. Replace the placeholder before saving; update the pin deliberately.
- Read `index.json` from a local checkout at that revision, or fetch it with `gh api -H "Accept: application/vnd.github.raw+json" "repos/aaronshaf/skills/contents/index.json?ref=<tag-or-commit>"`, or without authentication from `https://raw.githubusercontent.com/aaronshaf/skills/<tag-or-commit>/index.json`. Use the same revision for every file; fall back to the root `README.md` router only if the index is unavailable.
- Select and load only 1–3 relevant prompts. Default to read-only improvement suggestions: use `audit` mode; if a prompt cannot run read-only, only recommend it.
- Return one deduplicated, ranked findings list using `schemas/findings.md`. Make local edits only when the user requests them, and get approval for external or destructive actions.
- For UI design, or for writing HTML, CSS, or client-side JS, load `research-and-design/design.md` from the same revision (the optional `web-design` skill does this). Follow its visual defaults and consult its upstream references live.
```
<!-- generated:pointer:end -->

Get the current commit with `git rev-parse HEAD` in this library. To install either skill in a target repo, copy its folder from `.agents/skills/` to the target's `.agents/skills/` (Codex, OpenCode) or `.claude/skills/` (Claude Code).

Each prompt is self-contained; frontmatter defines its purpose, mode, and scope. Fill placeholders or leave them for defaults. Load only selected prompts. Resolve library paths relative to this library and perform work in the target repo.

Defaults: single agent, local uncommitted edits, and approval for destructive, paid, or external actions. Read-only results use the [findings schema](schemas/findings.md). Cost: low = limited reading; medium = targeted investigation and verification; high = multiple fixtures, workers, or integration tests.

## Categories

<!-- generated:categories:start -->
- [improve/](improve/README.md) — Make one verified improvement in the target repo.
- [review/](review/README.md) — Review architecture, reliability, agent interfaces, web pages in the browser, and changes before merging, or protect a critical flow.
- [agents/](agents/README.md) — Configure, coordinate, evaluate, and maintain agents and prompts.
- [ops/](ops/README.md) — Diagnose CI failures, triage repository work, and audit access and agent environments.
- [research-and-design/](research-and-design/README.md) — Investigate technical questions, evaluate technologies, explain systems, or explore interfaces.
<!-- generated:categories:end -->

## Maintain

Use [agents/curate-prompts.md](agents/curate-prompts.md). Inspirations and upstream references are credited in [CREDITS.md](CREDITS.md). Keep only reusable agent prompts; write condensed, original instructions with source links. Use lowercase hyphenated names and one level of category folders. Never store secrets, personal infrastructure details, or private URLs.

Add or edit prompts with the frontmatter fields used by existing prompts. `id` is the path without `.md`. Frontmatter uses one key per line and JSON-compatible YAML values so the scripts need only Python's standard library. Then run:

```sh
python3 scripts/build_index.py
python3 scripts/check.py
```

Don't edit generated tables or category hubs by hand. To enable the optional pre-commit hook, run `git config core.hooksPath .githooks`. All checks run locally.

Routing evals are in [evals/routing-cases.json](evals/routing-cases.json); `python3 scripts/check.py --route "your symptom"` shows the deterministic keyword matches.
