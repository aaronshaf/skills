---
name: web-design
description: Design, build, or review UI, or write HTML, CSS, and client-side JavaScript, using the design standards and live upstream references in aaronshaf/skills.
---

# Web design

1. Load `research-and-design/design.md` from the public library `aaronshaf/skills`. Use the revision pinned in the target repo's `AGENTS.md`, otherwise `main`. Read it from the user's checkout, `PROMPTS_HOME`, or the enclosing library if that matches the revision; otherwise fetch it with `gh` or an unauthenticated raw URL:

   ```sh
   gh api -H "Accept: application/vnd.github.raw+json" "repos/aaronshaf/skills/contents/research-and-design/design.md?ref=REF"
   # or: curl -fsSL "https://raw.githubusercontent.com/aaronshaf/skills/REF/research-and-design/design.md"
   ```

   If the library is inaccessible, report the access problem; don't substitute other copies or expose credentials.
2. Follow that prompt. For design work, start from concrete references and design tokens, and consult both Hallmark and Impeccable live, plus the conditional references it lists. Apply the library's visual defaults and precedence rules.
3. For any HTML, CSS, or client-side JS, search and read [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) before coding, and prefer native browser features. Use the `web` variant when the task doesn't involve visual design.
4. Implement only changes the user requested. Verify the result, and report the references used and any deviations from the visual defaults.
