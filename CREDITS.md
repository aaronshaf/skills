# Credits

Every prompt in this library is an original, agent-first formulation. The public engineering posts, projects, papers, and ideas listed below inspired them; none of the prompt text is a verbatim copy. External design and web-platform guidance is linked upstream rather than reproduced here, so those projects stay the source of truth.

Each prompt also keeps its own `Sources:` line. This page collects those links and adds the inspirations that are referenced in a prompt's body or in the research notes behind it.

## Improve

### [improve/bugs.md](improve/bugs.md): Fix a reproducible bug

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@bcherny](https://x.com/bcherny/status/2136639215517786301), [@markomarinovic](https://x.com/markomarinovic/status/2137203600233513225)

### [improve/cost.md](improve/cost.md): Reduce resource use

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@theo](https://x.com/theo/status/2136193763924226372), [@theo](https://x.com/theo/status/2136193758953976207), [@theo](https://x.com/theo/status/2136193768747589704), [@voidzerodev](https://x.com/voidzerodev/status/2135723066466472221), [@seaplo_](https://x.com/seaplo_/status/2132901574573691219), [@janwilmake](https://x.com/janwilmake/status/2105944817884709178), [@nachoiacovino](https://x.com/nachoiacovino/status/2137625620565631036), [@yonasbe](https://x.com/yonasbe/status/2135434669302620551)

### [improve/guardrails.md](improve/guardrails.md): Enforce agent rules and check documentation

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@bcherny](https://x.com/bcherny/status/2136639215517786301), [@ronanyeah](https://x.com/ronanyeah/status/2126801736925126941), [@mattpocockuk](https://x.com/mattpocockuk/status/2111708560715292675), [@simplifyinAI](https://x.com/simplifyinAI/status/2135745833790562581), [Anthropic Claude Opus 5.6 and Sonnet 5.6 System Card, "Overcaution" section](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card), [seraph (@goseraph)](https://x.com/goseraph/status/2132468153506824436)
- Idea: Anthropic, [Claude Opus 5.6 and Sonnet 5.6 System Card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) (December 21, 2026), the "Overcaution" section under 6.1.2, informed the review that starts from project goals and removes constraints agents saved for themselves.
- Idea: seraph ([@goseraph](https://x.com/goseraph/status/2132468153506824436)) reported on an audit of 713 agent memory files, which informed the attention to accumulating restrictions in shared memory and the later check for returning rules.

### [improve/improve.md](improve/improve.md): Improve a codebase with evidence

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@DanielLockyer](https://x.com/DanielLockyer/status/2135408273688051896), [@thorstenball](https://x.com/thorstenball/status/2127762675665113136), [@poteto](https://x.com/poteto/status/2127183911050690606), [@mvanhorn](https://x.com/mvanhorn/status/2126782130005098519), [@poteto](https://x.com/poteto/status/2117437607940681849), [@Yuchenj_UW](https://x.com/Yuchenj_UW/status/2122034320823247091)
- Idea: Eliyahu M. Goldratt's Theory of Constraints: a system's throughput is limited by its single biggest bottleneck, so relieve that bottleneck first and then remeasure.

### [improve/simplify.md](improve/simplify.md): Remove clutter and simplify code

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@kostyniuk00](https://x.com/kostyniuk00/status/2137129226398470184), [@kostyniuk00 (compatibility)](https://x.com/kostyniuk00/status/2136802100671578275), [@theo](https://x.com/theo/status/2136193762397438207), [@championswimmer](https://x.com/championswimmer/status/2103926500198101334)

### [improve/speed.md](improve/speed.md): Speed up runtime, builds, or CI

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@theo](https://x.com/theo/status/2136193758953976207), [@theo](https://x.com/theo/status/2136193768747589704), [@voidzerodev](https://x.com/voidzerodev/status/2135723066466472221), [@_dylanga](https://x.com/_dylanga/status/2117099613022732412), [@nachoiacovino](https://x.com/nachoiacovino/status/2137625620565631036), [@JinjingLiang](https://x.com/JinjingLiang/status/2107573324150984949), [@yonasbe](https://x.com/yonasbe/status/2135434669302620551), [@BHolmesDev](https://x.com/BHolmesDev/status/2138010573598032078), [Daniel Lockyer (@DanielLockyer)](https://x.com/DanielLockyer/status/2138274910799605949)
- Idea: Eliyahu M. Goldratt's Theory of Constraints: a system's throughput is limited by its single biggest bottleneck, so relieve that bottleneck first and then remeasure.

### [improve/tests.md](improve/tests.md): Improve or prune tests

- Sources: [danielwh2/improve](https://github.com/danielwh2/improve), [@kostyniuk00](https://x.com/kostyniuk00/status/2137524258267935171), [@theo](https://x.com/theo/status/2136193767246094538), [@carlsverre](https://x.com/carlsverre/status/2123834716893954474), [@nachoiacovino](https://x.com/nachoiacovino/status/2137625620565631036), [@yonasbe](https://x.com/yonasbe/status/2135434669302620551), [@BHolmesDev](https://x.com/BHolmesDev/status/2138010573598032078), [Alex Lavaee (@alexlavaee)](https://x.com/alexlavaee/status/2137976549903409194), [@poteto](https://x.com/poteto/status/2090546476464451907), [Matt Pocock's /tdd skill](https://www.aihero.dev/skills-tdd), [Bartosz Nitka, "Vane: Formal Verification in the Age of Clankers"](https://niteria.github.io/posts/vane-formal-verification-in-the-age-of-clankers/), [Addy Osmani (@addyosmani)](https://x.com/addyosmani/status/2138534760326774900), [@BHolmesDev (verification checklist)](https://x.com/bholmesdev/status/2138414486814089223)
- Idea: Bartosz Nitka, ["Vane: Formal Verification in the Age of Clankers"](https://niteria.github.io/posts/vane-formal-verification-in-the-age-of-clankers/) (December 9, 2026), and [aurora-silicon/vane](https://github.com/aurora-silicon/vane), inspired the agent-proof verification gates for proof-driven development. Google's [anneal](https://github.com/google/anneal) is referenced as a similar approach.
- Idea: [Addy Osmani (@addyosmani)](https://x.com/addyosmani/status/2138534760326774900) (December 31, 2026) inspired the guidance on learning from defects found in review while keeping people responsible for auditing verification checks.
- Idea: Ben Holmes' [verification checklist](https://x.com/bholmesdev/status/2138414486814089223) inspired the iterative tuning of CI parallelization; TLA-ts was added as another model-checking option.

## Review

### [review/agent-interfaces.md](review/agent-interfaces.md): Review interfaces used by agents

- Sources: [@shadcn](https://x.com/shadcn/status/2123034938211815730), [@matt_ambrogi](https://x.com/matt_ambrogi/status/2122722680784687600), [@DavidKPiano](https://x.com/DavidKPiano/status/2101638219586797786), [@johnroodepic](https://x.com/johnroodepic/status/2100761162648539409)

### [review/architecture.md](review/architecture.md): Review architecture layer by layer

- Sources: [@zevorn86488](https://x.com/zevorn86488/status/2137173419099902439), [@steveruizok](https://x.com/steveruizok/status/2124233664326467953), [@jussisaur](https://x.com/jussisaur/status/2124089969413349738), [@thdxr](https://x.com/thdxr/status/2115141414384525605)
- Further reading linked in the prompt: [mattpocock/skills: improve-codebase-architecture](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture)

### [review/chrome-devtools.md](review/chrome-devtools.md): Test web pages with Chrome DevTools

- Sources: [Chrome DevTools](https://developer.chrome.com/docs/devtools), [Chrome DevTools for agents](https://github.com/ChromeDevTools/chrome-devtools-mcp), [Sam Rose (@samwho)](https://x.com/samwho/status/2138314134546440269), [Playwright](https://playwright.dev/docs/emulation)
- Idea: Sam Rose's thread inspired the rendering, accessibility, vision-emulation, and FPS-meter guidance.
- Further reading linked in the prompt: [setup](https://developer.chrome.com/docs/devtools/agents/get-started), [upstream skills](https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/main/skills), [tool reference](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md), [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/), [CDP session](https://playwright.dev/docs/api/class-cdpsession), [Console](https://developer.chrome.com/docs/devtools/console), [Issues](https://developer.chrome.com/docs/devtools/issues), [Network](https://developer.chrome.com/docs/devtools/network/reference), [offline](https://developer.chrome.com/docs/devtools/network/reference#offline), [Request conditions](https://developer.chrome.com/docs/devtools/request-conditions), [Playwright routing](https://playwright.dev/docs/network), [Performance](https://developer.chrome.com/docs/devtools/performance), [Core Web Vitals](https://web.dev/articles/vitals), [Rendering](https://developer.chrome.com/docs/devtools/rendering/performance), [Emulate media features](https://developer.chrome.com/docs/devtools/rendering/emulate-css), [Emulate vision deficiencies](https://developer.chrome.com/docs/devtools/rendering/apply-effects), [accessibility tree](https://developer.chrome.com/docs/devtools/accessibility/reference), [Playwright aria snapshot](https://playwright.dev/docs/aria-snapshots), [contrast](https://developer.chrome.com/docs/devtools/accessibility/contrast), [Lighthouse](https://developer.chrome.com/docs/devtools/lighthouse), [VoiceOver](https://support.apple.com/guide/voiceover/welcome/mac), [device mode](https://developer.chrome.com/docs/devtools/device-mode), [Sensors](https://developer.chrome.com/docs/devtools/sensors), [cookies](https://developer.chrome.com/docs/devtools/application/cookies), [service workers](https://developer.chrome.com/docs/devtools/progressive-web-apps), [Application](https://developer.chrome.com/docs/devtools/application), [Memory](https://developer.chrome.com/docs/devtools/memory-problems), [Coverage](https://developer.chrome.com/docs/devtools/coverage), [Chromium coverage](https://playwright.dev/docs/api/class-coverage), [Recorder](https://developer.chrome.com/docs/devtools/recorder), [screenshots](https://playwright.dev/docs/screenshots)

### [review/critical-flows.md](review/critical-flows.md): Protect a critical user flow

- Sources: [@alexlavaee](https://x.com/alexlavaee/status/2129634002181177590), [@KingBootoshi](https://x.com/KingBootoshi/status/2129532783521616088), [@bcherny](https://x.com/bcherny/status/2136639215517786301), [@headinthebox](https://x.com/headinthebox/status/2123493461685047633), [@BHolmesDev](https://x.com/BHolmesDev/status/2138010573598032078)

### [review/merge-risk.md](review/merge-risk.md): Assess the risk of merging a change

- Sources: [@zachlloydtweets](https://x.com/zachlloydtweets/status/2118808092066672933), [@BHolmesDev (Ben Holmes's post)](https://x.com/BHolmesDev/status/2118807366250721741), [@yonasbe](https://x.com/yonasbe/status/2135434669302620551), [@BHolmesDev](https://x.com/BHolmesDev/status/2138010573598032078)

### [review/reliability.md](review/reliability.md): Audit reliability

- Sources: [@markomarinovic](https://x.com/markomarinovic/status/2136861596882231364), [@BHolmesDev](https://x.com/BHolmesDev/status/2138010573598032078)

## Agents

### [agents/curate-prompts.md](agents/curate-prompts.md): Curate prompts and audit skills

- Sources: [@Bentist](https://x.com/Bentist/status/2136316126522933457), [@cathrynlavery](https://x.com/cathrynlavery/status/2137032097261068473), [@wagslane](https://x.com/wagslane/status/2118146512349978783), [@housecor](https://x.com/housecor/status/2123757037985124469)

### [agents/decision-framework.md](agents/decision-framework.md): Capture, test, and apply project decision guidance

- Sources: [@poteto](https://x.com/poteto/status/2137630422595231887), [@Voxyz_ai](https://x.com/Voxyz_ai/status/2137641376598630413)
- The `decide` mode draws on Zephyr ([@Zephyr_hg](https://x.com/Zephyr_hg/status/2137808876317897048)), "the art of deciding": framing the decision, matching deliberation to reversibility, opportunity cost, second-order effects, premortems, weighing criteria, inversion, recording predictions before the outcome, and kill criteria. Ole Lehmann ([@itsolelehmann](https://x.com/itsolelehmann/status/2071879321535619222)) informed the premortem framing and its synthesis of likely and dangerous failures. [cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) informed skipping ceremony for small reversible choices and turning failure paths into stop checks. The [37signals decisions skill](https://github.com/c-sonnier/37signals-decisions-skill) informed asking whether a decision is needed at all and applying only the checks that matter.

### [agents/evals-from-history.md](agents/evals-from-history.md): Build agent evals from past failures

- Sources: [@theo](https://x.com/theo/status/2136193760891724100)

### [agents/orchestrator.md](agents/orchestrator.md): Coordinate delegated agent work

- Sources: [@ryanflorence](https://x.com/ryanflorence/status/2134113319602831369), [@DanielLockyer](https://x.com/DanielLockyer/status/2135408273688051896), [@Steve_Yegge](https://x.com/Steve_Yegge/status/2121671447810888185), [@ira_kudriashova](https://x.com/ira_kudriashova/status/2088001409811918882), [@Austen](https://x.com/Austen/status/2116970432792330424), [Letta](https://www.letta.com/blog/studying-swarm-architectures/), [Peter Albert](https://x.com/peter_albert_/status/2137927959788859579)

### [agents/shared-agent-home.md](agents/shared-agent-home.md): Plan a shared home for agent instructions

- Sources: [@mattpocockuk](https://x.com/mattpocockuk/status/2120847356539400629), [home repo guide](https://www.aihero.dev/the-home-repo-pattern)

### [agents/workflow-audit.md](agents/workflow-audit.md): Audit agent workflow efficiency

- Sources: [@ryanthawks](https://x.com/ryanthawks/status/2137331677206552857), [@theo](https://x.com/theo/status/2136193755938222190), [@theo (tool calls)](https://x.com/theo/status/2136193757372686745), [@theo (retention)](https://x.com/theo/status/2136193754206015597), [@grok](https://x.com/grok/status/2123510361538105742), [@kentcdodds](https://x.com/kentcdodds/status/2124300654357491798), [@thdxr](https://x.com/thdxr/status/2122377981087674641)

### [agents/working-instructions.md](agents/working-instructions.md): Lean agent working instructions

- Sources: [@trq212](https://x.com/trq212/status/2136923689232855137), [@vineerpasam](https://x.com/vineerpasam/status/2137157569718468858), [@andrestaltz](https://x.com/andrestaltz/status/2133117186608865570), [@poteto](https://x.com/poteto/status/2127183911050690606), [@thorstenball](https://x.com/thorstenball/status/2127762675665113136), [@poteto](https://x.com/poteto/status/2104744961904394699), [@mattpocockuk](https://x.com/mattpocockuk/status/2115023694942662985), [@mitsuhiko](https://x.com/mitsuhiko/status/2123178624933339423), [@nateberkopec](https://x.com/nateberkopec/status/2121392732258341151), [Amazon minimal-change study](https://arxiv.org/abs/2612.04613), [@nachoiacovino](https://x.com/nachoiacovino/status/2137625620565631036)
- Upstream reference consulted live: [Cloudflare Patterns](https://cloudflarepatterns.com/) by [Polylane](https://polylane.com), [MIT-licensed source](https://github.com/coreplanelabs/cloudflare-patterns)

## Ops

### [ops/agent-environment-audit.md](ops/agent-environment-audit.md): Audit an agent development environment

- Sources: [@brian_lovin](https://x.com/brian_lovin/status/2119464457935945758), [@1Password](https://x.com/1Password/status/2121410540467609744), [Patrick Toulme](https://x.com/PatrickToulme/status/2137622937284833301)

### [ops/ci-failures.md](ops/ci-failures.md): Diagnose CI failures from webhooks

- Sources: [@theo](https://x.com/theo/status/2136175494228033739)

### [ops/network-access.md](ops/network-access.md): Audit network access defensively

- Sources: [@29meat_ai](https://x.com/29meat_ai/status/2137087112495456510), [@hqmank](https://x.com/hqmank/status/2114543584292536320)

### [ops/triage.md](ops/triage.md): Triage stale issues and pull requests

- Sources: [@theo](https://x.com/theo/status/2136193765660610755)

## Research and design

### [research-and-design/design.md](research-and-design/design.md): Design and build web interfaces

- Inspirations: [@ryanflorence](https://x.com/ryanflorence/status/2130377648316801055) (several distinct UI directions, then refine the chosen one); [@rafalwilinski](https://x.com/rafalwilinski/status/2136056899002868005) (custom frontend ideas from past sessions); [@Ibelick](https://x.com/Ibelick/status/2128766346716500384) (extracting a design language from a visual reference); [@EstebanSuarez](https://x.com/EstebanSuarez/status/2123124118350610889) (interaction review); [@ctatedev](https://x.com/ctatedev/status/2122816672625275030) (interaction review); [@wesbos](https://x.com/wesbos/status/2113249938125553867) (comparing versions against a reference); [@imuratalpay](https://x.com/imuratalpay/status/2123745913063477684) (comparing versions against a reference); Grant Evans ([@gwevans6](https://x.com/gwevans6/status/2137586906267357289)) (content hierarchy, progressive disclosure, and concise UI copy)
- Upstream references consulted live: [Hallmark](https://github.com/nutlope/hallmark); [Impeccable](https://github.com/pbakaus/impeccable); [Anthropic's frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design); [Taste Skill](https://github.com/Leonxlnx/taste-skill); [Elaya's ai-design-skills](https://github.com/elayadesign/ai-design-skills), including [its landing-page guide](https://raw.githubusercontent.com/elayadesign/ai-design-skills/main/skills/landing-page-design/SKILL.md); [Emil Kowalski's skills](https://github.com/emilkowalski/skills), including [learn-taste](https://github.com/emilkowalski/skills/tree/main/skills/learn-taste); [Vercel's web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines); [the shadcn skill](https://github.com/shadcn-ui/ui/tree/main/skills/shadcn); [ui-sdk](https://github.com/vercel-labs/ui); [Atlassian's atlassian-design skill](https://github.com/atlassian/atlassian-mcp-server/blob/main/skills/atlassian-design/SKILL.md); [Google's DESIGN.md format](https://github.com/google-labs-code/design.md); [Goeist font](https://github.com/shadcn-labs/goeist-font); [Google Chrome's Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance)
- Reference sources for agents: [ThinkUI](https://github.com/Dionisselami/thinkui), [Refero](https://github.com/referodesign/refero_skill), [Mobbin MCP](https://mobbin.com/mcp)
- Idea: Dionis ([@Dionisselamii](https://x.com/Dionisselamii/status/2138260053794726359)) (December 30, 2026) inspired replacing vague style feedback with concrete references and tools.

### [research-and-design/evaluate-technology.md](research-and-design/evaluate-technology.md): Evaluate a technology against a real problem

- Sources: [@mattpocockuk](https://x.com/mattpocockuk/status/2122618527840354327)

### [research-and-design/explain-system.md](research-and-design/explain-system.md): Explain a subsystem

- Sources: [@karpathy](https://x.com/karpathy/status/2105819303471976479), [Sam Rose (@samwho)](https://x.com/samwho/status/2138314134546440269), [GitHub's code-tour](https://github.com/github/awesome-copilot/tree/main/skills/code-tour), [Microsoft CodeTour](https://github.com/microsoft/codetour)
- Idea: Sam Rose's thread inspired the interaction, accessibility, and rendering guidance for interactive illustrations.

### [research-and-design/elicit.md](research-and-design/elicit.md): Interview me to draw out requirements, judgment, or know-how

- Sources: [@nurijanian](https://x.com/nurijanian/status/2124406133427167445), [Matt Pocock's /grilling](https://www.aihero.dev/skills-grilling), [@trq212](https://x.com/trq212/status/2005315279455142243), [Addy Osmani's interview-me](https://github.com/addyosmani/agent-skills/blob/main/skills/interview-me/SKILL.md), [Hermes Field Kit interview-me](https://github.com/asimons81/hermes-field-kit/blob/main/skills/interview-me/SKILL.md)
- Also informed by: [Matt Pocock's /grill-me](https://www.aihero.dev/skills-grill-me) and [/grill-with-docs](https://www.aihero.dev/skills-grill-with-docs), [Sorbh/interview-me](https://github.com/Sorbh/interview-me), [d-wwei/Product-Prd-Skill](https://github.com/d-wwei/Product-Prd-Skill), and [curiositech/windags-skills tacit expertise elicitation](https://github.com/curiositech/windags-skills).
- Ideas: interview methods named by George Nurijanian, including John Flanagan's critical incident technique, Rob Fitzpatrick's *The Mom Test*, the cognitive interview (Ronald Fisher and Edward Geiselman), laddering (Thomas Reynolds and Jonathan Gutman), George Kelly's repertory grid, Gary Klein's Critical Decision Method, David Grove's Clean Language, and saturation from grounded theory (Barney Glaser and Anselm Strauss).

### [research-and-design/research.md](research-and-design/research.md): Research a technical problem

- Sources: [@kitlangton](https://x.com/kitlangton/status/2137251262165111275), [@GuillaumeBardet](https://x.com/GuillaumeBardet/status/2118657239217041552), [@poteto](https://x.com/poteto/status/2137630422595231887), [@Voxyz_ai](https://x.com/Voxyz_ai/status/2137641376598630413), [Matt Van Horn's last30days](https://github.com/mvanhorn/last30days-skill)

### [research-and-design/teach.md](research-and-design/teach.md): Teach and learn

- Sources: [Jane Street socratic-tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md), [taeold socratic-tutor](https://github.com/taeold/socratic-tutor-skill/blob/main/SKILL.md), [Learning Commons agent-skills](https://github.com/learning-commons-org/agent-skills/tree/main/skills), [Anthropic k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills), [human-skill-tree](https://github.com/24kchengYe/human-skill-tree/tree/master/skills), [education-agent-skills](https://github.com/GarethManning/education-agent-skills), [Openclaw-Study-Coach](https://github.com/X-RayLuan/Openclaw-Study-Coach), [Sharan0516/socratic-tutor](https://github.com/Sharan0516/socratic-tutor), [learning-studio](https://github.com/SparkedbyAmie/learning-studio), [deep-learn](https://github.com/shbhatnagar/deep-learn/blob/main/skills/deep-learn/SKILL.md), [Matt Pocock teach](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md), [henkisdabro tutor](https://github.com/henkisdabro/wookstar-claude-plugins/tree/main/plugins/tutor), [socratic-teaching-scaffolds](https://github.com/lyndonkl/claude/blob/main/skills/socratic-teaching-scaffolds/SKILL.md), [Jellypod school-skills](https://github.com/Jellypod-Inc/school-skills)
- [Jane Street socratic-tutor](https://github.com/janestreet/agent_skills), MIT ([license](https://github.com/janestreet/agent_skills/blob/master/LICENSE.md)): diagnostic placement, one-question turns, mastery evidence, and saving and resuming sessions.
- [Daniel Lee's socratic-tutor](https://github.com/taeold/socratic-tutor-skill), MIT ([license](https://github.com/taeold/socratic-tutor-skill/blob/main/LICENSE.md)): adapted from Jane Street's tutor; pausing for learner questions, tracing changing states, framing unusual examples, supporting learners with no starting point, and connecting lessons to the overall goal.
- [Learning Commons agent-skills](https://github.com/learning-commons-org/agent-skills), Apache-2.0 ([license](https://github.com/learning-commons-org/agent-skills/blob/main/LICENSE)): grounding lessons in standards, aligning student work and scoring, and reviewing and fixing lessons.
- [Anthropic k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills), Apache-2.0 ([license](https://github.com/anthropics/k12-teacher-skills/blob/main/LICENSE)): teacher preparation, differentiated lessons that keep a common objective, and misconception-based checks.
- [human-skill-tree](https://github.com/24kchengYe/human-skill-tree), AGPL-3.0-or-later, with SKILL.md files also available under MIT ([license](https://github.com/24kchengYe/human-skill-tree/blob/master/LICENSE)): matching study techniques to the task, multiple representations in math, and adapting to different curricula.
- [education-agent-skills](https://github.com/GarethManning/education-agent-skills), CC BY-SA 4.0 ([license](https://github.com/GarethManning/education-agent-skills/blob/main/LICENSE)): retrieval before re-teaching, graduated hints, error diagnosis, confidence calibration, teach-back, unassisted checks, and spacing and interleaving.
- [Openclaw-Study-Coach](https://github.com/X-RayLuan/Openclaw-Study-Coach), MIT ([license](https://github.com/X-RayLuan/Openclaw-Study-Coach/blob/main/LICENSE)): grade-dependent tone, subject-specific tutoring, and short activities parents can do with children.
- [Sharan0516/socratic-tutor](https://github.com/Sharan0516/socratic-tutor), no license found: age bands, hands-on experiments, simulations, and responding to disengagement.
- [learning-studio](https://github.com/SparkedbyAmie/learning-studio), CC BY 4.0 ([license](https://github.com/SparkedbyAmie/learning-studio/blob/main/LICENSE)): parent-created printable packets, gradually increasing difficulty, and using learners' interests.
- [deep-learn](https://github.com/shbhatnagar/deep-learn), MIT ([license](https://github.com/shbhatnagar/deep-learn/blob/main/LICENSE)): prerequisite trees, layered why-questions, diagrams, and plain-language explanations.
- [Matt Pocock teach](https://github.com/mattpocock/skills), MIT ([license](https://github.com/mattpocock/skills/blob/main/LICENSE)): tying lessons to the learner's purpose, using trusted sources, and reusable lessons and learning records.
- [henkisdabro tutor](https://github.com/henkisdabro/wookstar-claude-plugins), MIT ([license](https://github.com/henkisdabro/wookstar-claude-plugins/blob/main/LICENSE)): teaching before testing new material, grading reasoning, targeted repairs, and review intervals.
- [socratic-teaching-scaffolds](https://github.com/lyndonkl/claude), MIT ([license](https://github.com/lyndonkl/claude/blob/main/LICENSE)): fading from modeled examples through partial work to independent practice, and explaining when questions stall.
- [Jellypod school-skills](https://github.com/Jellypod-Inc/school-skills), MIT ([license](https://github.com/Jellypod-Inc/school-skills/blob/main/LICENSE)): hint-based homework guidance that leaves graded work to the student, and classroom rubrics and study materials.
- Referenced learning resources: [Learning Commons Knowledge Graph](https://github.com/learning-commons-org/knowledge-graph), [Khan Academy](https://www.khanacademy.org/), and [PhET Interactive Simulations](https://phet.colorado.edu/). No content from these sources was copied.

### [research-and-design/k12-subjects.md](research-and-design/k12-subjects.md): K-12 subject map

- Sources: [Learning Commons Knowledge Graph](https://docs.learningcommons.org/knowledge-graph/datasets/standards/us-academic-standards), [Common Core Mathematics](https://corestandards.org/wp-content/uploads/2023/09/ADA-Compliant-Math-Standards.pdf), [Common Core English Language Arts](https://corestandards.org/wp-content/uploads/2023/09/ELA_Standards1.pdf), [NGSS](https://www.nextgenscience.org/search-standards), [NCSS C3 Framework](https://www.socialstudies.org/c3), [Khan Academy](https://www.khanacademy.org/), [Illustrative Mathematics](https://im.kendallhunt.com/), [Open Up Resources math](https://www.openupresources.org/math-curricula/), [OpenStax](https://openstax.org/subjects), [PhET](https://phet.colorado.edu/en/), [OpenSciEd](https://openscied.org/instructional-materials/), [Core Knowledge Sequence](https://www.coreknowledge.org/free-resource/core-knowledge-sequence/), [CSTA computer science standards](https://csteachers.org/k12standards/), [Well-Trained Mind](https://welltrainedmind.com/a/classical-education/), [AmblesideOnline](https://amblesideonline.org/curriculum/), [human-skill-tree K-12](https://github.com/24kchengYe/human-skill-tree/tree/master/skills)
- The grade-band map and prerequisite chains are an original summary informed by these standards and curricula. No content was copied.

- [Learning Commons Knowledge Graph](https://docs.learningcommons.org/knowledge-graph/datasets/standards/us-academic-standards): code MIT; data licensed per dataset, including CC BY 4.0, CC0, and restricted content ([terms](https://github.com/learning-commons-org/knowledge-graph/blob/main/LICENSE.md)).
- [Common Core Mathematics](https://corestandards.org/wp-content/uploads/2023/09/ADA-Compliant-Math-Standards.pdf): NGA Center and CCSSO public license, with a separate commercial license ([terms](https://thecorestandards.org/public-license/)).
- [Common Core English Language Arts](https://corestandards.org/wp-content/uploads/2023/09/ELA_Standards1.pdf): NGA Center and CCSSO public license, with a separate commercial license ([terms](https://thecorestandards.org/public-license/)).
- [NGSS](https://www.nextgenscience.org/search-standards): copyrighted; free educational use granted to states, schools, teachers, and nonprofits under the NGSS Public License ([terms](https://www.nextgenscience.org/ngss-trademarks-and-copyright/ngss-trademarks-and-copyright)).
- [NCSS C3 Framework](https://www.socialstudies.org/c3): NCSS permits free reproduction with citation ([terms](https://www.socialstudies.org/c3)).
- [Khan Academy](https://www.khanacademy.org/): mostly CC BY-NC-SA ([terms](https://support.khanacademy.org/hc/en-us/articles/202262954-Can-I-use-Khan-Academy-s-videos-name-materials-links-in-my-project)).
- [Illustrative Mathematics](https://im.kendallhunt.com/): original IM K–12 Math CC BY 4.0; newer v.360 CC BY-NC 4.0 ([terms](https://illustrativemathematics.org/licensing-information/)).
- [Open Up Resources math](https://www.openupresources.org/math-curricula/): varies by curriculum and edition, including CC BY 4.0 and CC BY-NC 4.0 ([terms](https://www.openupresources.org/help-support/licensing-questions/)).
- [OpenStax](https://openstax.org/subjects): mostly CC BY-NC-SA 4.0; some earlier editions CC BY ([terms](https://openstax.org/license)).
- [PhET](https://phet.colorado.edu/en/): CC BY-NC for the current simulation library ([terms](https://phetsims.substack.com/p/a-small-change-to-support-a-big-mission)).
- [OpenSciEd](https://openscied.org/instructional-materials/): middle school CC BY 4.0; elementary and high school CC BY-NC ([terms](https://openscied.org/knowledge/what-does-it-mean-that-these-units-are-licensed-as-cc-by-4-0/)).
- [Core Knowledge Sequence](https://www.coreknowledge.org/free-resource/core-knowledge-sequence/): CC BY-NC-SA 4.0 for materials Core Knowledge marks as covered; other material requires permission ([terms](https://www.coreknowledge.org/terms-of-use/)).
- [CSTA computer science standards](https://csteachers.org/k12standards/): custom terms allowing noncommercial reuse, attribution, and share-alike ([terms](https://csteachers.org/k12standards/)).
- [Well-Trained Mind](https://welltrainedmind.com/a/classical-education/): copyrighted, all rights reserved; free to read ([terms](https://welltrainedmind.com/a/classical-education/)).
- [AmblesideOnline](https://amblesideonline.org/curriculum/): copyrighted; free private use, no public republication or commercial use ([terms](https://www.amblesideonline.org/license)).
- [human-skill-tree K-12](https://github.com/24kchengYe/human-skill-tree/tree/master/skills): AGPL-3.0-or-later; SKILL.md files also available under MIT ([terms](https://github.com/24kchengYe/human-skill-tree/blob/master/LICENSE)).
- Susan Wise Bauer's [classical approach to history](https://welltrainedmind.com/a/a-classical-approach-to-history/), copyrighted by Well Trained Mind Press, informed the optional classical history cycle.

## Notes

- [danielwh2/improve](https://github.com/danielwh2/improve) inspired the structure of the `improve/` lenses. Those prompts were rewritten in original wording during the originality pass.
- The [Amazon minimal-change study](https://arxiv.org/abs/2612.04613) (Desai, Wu, and Sengamedu, "Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It", accepted at the AAAI-27 Workshop on Agentic Software Engineering) informed the minimal-change rule in [agents/working-instructions.md](agents/working-instructions.md).
- @theo's prompt series on speeding up and auditing agent workflows informed several prompts across `improve/`, `agents/`, and `ops/`.
- [@simplifyinAI](https://x.com/simplifyinAI/status/2135745833790562581) inspired moving recurring agent mistakes from prose rules into enforced checks, used in [improve/guardrails.md](improve/guardrails.md).
- Nacho Iacovino ([@nachoiacovino](https://x.com/nachoiacovino/status/2137625620565631036)) inspired the CI, test-pruning, and API-usage guidance in [improve/speed.md](improve/speed.md), [improve/cost.md](improve/cost.md), and [improve/tests.md](improve/tests.md). [@JinjingLiang](https://x.com/JinjingLiang/status/2107573324150984949) shared guidance on concurrent GitHub Actions steps.
- Yonas Beshawred ([@yonasbe](https://x.com/yonasbe/status/2135434669302620551)) and [StarSling](https://github.com/starslingdev/skills) inspired the CI cancellation, test selection and sharding, checkout, runner, automated audit, and workflow security guidance in [improve/speed.md](improve/speed.md), [improve/cost.md](improve/cost.md), [improve/tests.md](improve/tests.md), and [review/merge-risk.md](review/merge-risk.md). Optional upstream references: [StarSling CI playbooks](https://starsling.dev/ci-playbooks) and [StarSling skills](https://github.com/starslingdev/skills).
- Ben Holmes of Warp ([@BHolmesDev](https://x.com/BHolmesDev/status/2138010573598032078)) inspired the agent verification guidance in [improve/tests.md](improve/tests.md) and [improve/speed.md](improve/speed.md): pruning implementation-coupled tests, faster lint and test runs, computer-use QA, property-based testing, and model checking. [Lauren Tan](https://x.com/poteto/status/2090546476464451907) describes this kind of maintenance as gardening. [Matt Pocock's /tdd skill](https://www.aihero.dev/skills-tdd) is an optional upstream reference.
- [Alex Lavaee (@alexlavaee)](https://x.com/alexlavaee/status/2137976549903409194) inspired the proof-driven development, implementation-proof, differential-testing, and automated mutation-testing guidance in [improve/tests.md](improve/tests.md).
- Letta's [Studying Swarm Architectures](https://www.letta.com/blog/studying-swarm-architectures/) ([announcement](https://x.com/Letta_AI/status/2137912782268068219)) inspired the guidance on choosing how workers communicate, budgeting for peer communication, and checking code-defined workflows in [agents/orchestrator.md](agents/orchestrator.md).
- Peter Albert of Viktor ([@peter_albert_](https://x.com/peter_albert_/status/2137927959788859579)) inspired the guidance in [agents/orchestrator.md](agents/orchestrator.md) on choosing between one agent and multiple agents, dedicated coordinators for ongoing work, flat coordination, and communication across projects.
- [Patrick Toulme (@PatrickToulme)](https://x.com/PatrickToulme/status/2137622937284833301) inspired the periodic ablation of skills, MCP servers, and agent instructions in [ops/agent-environment-audit.md](ops/agent-environment-audit.md).
