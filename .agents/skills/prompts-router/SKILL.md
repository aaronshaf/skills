---
name: prompts-router
description: Select and run prompts from the public aaronshaf/skills library to review or improve the current code repository. Use when the user asks for repository improvement suggestions or points to that library.
---

# Prompts router

1. **Locate the library.** Use the revision pinned in the target repo's `AGENTS.md`. If none is pinned, use `main` and record the resolved commit for all subsequent reads.
   - Local: use a checkout named by the user or `PROMPTS_HOME`, or the enclosing library if this skill is installed there. Check that its revision matches the pin; don't change the checkout's state.
   - Remote: the repo is public, so `gh api` or an unauthenticated raw URL both work.

   ```sh
   gh api -H "Accept: application/vnd.github.raw+json" "repos/aaronshaf/skills/contents/index.json?ref=REF"
   # or: curl -fsSL "https://raw.githubusercontent.com/aaronshaf/skills/REF/index.json"
   ```

2. **Select.** Read only `index.json`. Match the user's request and a brief look at the target repo against each prompt's symptoms, keywords, and stacks. Choose 1–3 prompts, preferring the cheapest suitable ones. Use the index fallback for a general improvement request. Don't select orchestration unless the user requests delegation.
3. **Load.** Fetch only the selected `path` values from the same checkout or with the same `gh api` command and revision. Don't load the whole library or category hubs.
4. **Run.** Work in the target repo. Default to read-only suggestions: set `audit` where supported. If a selected prompt has no read-only mode, propose it without running it. Edit only when the user explicitly requests changes; follow each prompt's approval limits.
5. **Report.** For read-only work, fetch `schemas/findings.md` once and return one deduplicated, ranked list with severity, file, evidence, suggested_fix, and follow_up_prompt. Stop after reporting.

If the library is inaccessible, report the access problem; don't substitute other copies or expose credentials.
