## Improvement prompts

- When asked to review or improve this repo, use the public prompt library `aaronshaf/skills`, pinned to `<tag-or-commit>`. Replace the placeholder before saving; update the pin deliberately.
- Read `index.json` from a local checkout at that revision, or fetch it with `gh api -H "Accept: application/vnd.github.raw+json" "repos/aaronshaf/skills/contents/index.json?ref=<tag-or-commit>"`, or without authentication from `https://raw.githubusercontent.com/aaronshaf/skills/<tag-or-commit>/index.json`. Use the same revision for every file; fall back to the root `README.md` router only if the index is unavailable.
- Select and load only 1–3 relevant prompts. Default to read-only improvement suggestions: use `audit` mode; if a prompt cannot run read-only, only recommend it.
- Return one deduplicated, ranked findings list using `schemas/findings.md`. Make local edits only when the user requests them, and get approval for external or destructive actions.
- For UI design, or for writing HTML, CSS, or client-side JS, load `research-and-design/design.md` from the same revision (the optional `web-design` skill does this). Follow its visual defaults and consult its upstream references live.
