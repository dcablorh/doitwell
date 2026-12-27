# DoItWell

**One skill brings 18 professional roles into your coding agent’s workflow, from product strategy and branding through frontend implementation and visual review.**

Ask DoItWell to transform an entire product or focus on a specific screen, feature or audit. The same agent carries decisions between disciplines and checks the result. Full builds cover all applicable roles. Smaller tasks use the relevant subset.

## Start here

- [Master resource catalog](MASTER_SKILLS.md) — 195 numbered resources as of 2026-12-26, including agent skills, inspiration, UI components, motion, icons, visual assets and testing tools.
- [DoItWell skill](skills/doitwell/SKILL.md) — the agent's step-by-step research, selection, adaptation and verification process.
- [Agent instructions](AGENTS.md) — the rules to consult before substantive frontend changes.
- [Project integration](docs/PROJECT_INTEGRATION.md) — instructions for bringing DoItWell into any codebase.

## Install in one command

From your project's terminal (Node.js and npm/npx required):

```bash
npx skills add dcablorh/doitwell --skill doitwell
```

Choose the coding agent(s) you use when prompted, such as Codex, Claude Code or Cursor. To install once for all your projects on this machine:

```bash
npx skills add dcablorh/doitwell --skill doitwell -g
```

**No manual Git clone or Python setup is required.** The skills CLI fetches the skill and installs its instructions, four mode playbooks, design execution playbook and bundled catalog snapshot; it may use a temporary Git checkout internally. It does not install the resources listed in the catalog.

This repository is private. Your Git credentials, authenticated GitHub CLI (`gh auth login`) or SSH key must belong to an account with repository access. If HTTPS authentication fails, try:

```bash
npx skills add git@github.com:dcablorh/doitwell.git --skill doitwell
```

See the [skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for authentication and agent selection.

### Use it

Open your coding agent in the project and say:

> Use DoItWell to build this feature. Choose the appropriate mode, select only relevant resources, adapt them to our brand and existing stack, then implement and test the result.

The agent can also be asked to use `$doitwell` if its interface supports named skill invocation.

### Update it

```bash
# Update the project installation
npx skills update doitwell -p

# Or update the global installation
npx skills update doitwell -g
```

If update discovery cannot access the private repository, rerun the original install command with the same scope and authenticated account. Changes committed to GitHub are available on the next successful update; the installed snapshot does not update itself automatically. When authorized remote access exists, DoItWell can consult the latest catalog directly.

### Lightweight resource access

DoItWell reuses existing dependencies first, reads official documentation and inspiration remotely, then installs only what a task actually needs. It prefers skill installers, component registries, package managers, MCP connections and individual source files over cloning external repositories. Full clones are a last resort, not a setup step.

For contributors maintaining the catalog or users needing a manual offline export, a checkout and `python3 scripts/install_skill.py --dest ./exported-skills/doitwell` remain optional. See [project integration](docs/PROJECT_INTEGRATION.md).

## The 18 roles

The [role instructions and verification checks](skills/doitwell/SKILL.md#how-the-18-roles-work-together) ship inside the skill. Each role contributes to the same product and shared design system.

| Role | Responsibility |
|---|---|
| Product Strategist | Define the audience, primary job, value proposition and success condition. |
| Market Researcher | Compare relevant alternatives and actual customer language. |
| Brand Strategist | Assess the name, positioning, voice and differentiation. |
| Creative Director | Choose the overall concept and a memorable product-specific moment. |
| Brand Designer | Develop or refine the mark, wordmark, palette and identity rules within scope. |
| Art Director | Direct image subjects, crops, type treatments, composition and visual rhythm. |
| Product Designer | Map the end-to-end journey and prioritize screens and states. |
| UX Designer | Organize navigation, content, task steps and recovery paths. |
| Copywriter | Write headlines, actions, instructions and feedback in the brand voice. |
| UI Designer | Compose responsive screens with clear hierarchy and component variants. |
| Design System Engineer | Map DESIGN.md decisions to shared themes, tokens and reusable primitives. |
| Interaction Designer | Define triggers, state changes, cancellation and recovery for each key control. |
| Motion Designer | Set motion purpose, timing, easing, interruption and reduced-motion behavior. |
| Frontend Developer | Build the responsive experience with real data, actions, validation and routing. |
| Accessibility Specialist | Check semantics, accessible names, contrast, focus order and announcements. |
| Performance Engineer | Identify costly images, fonts, scripts and rendering work. |
| QA Engineer | Test critical and edge cases across affected routes, roles and devices. |
| Design Critic | Review the rendered work independently of the chosen concept against the brief and curated references. |

For example, on a quote comparison screen, the Product Designer defines how buyers compare offers. The Interaction Designer specifies what happens when buyers change the sorting criterion. The Frontend Developer connects it to the data. QA checks the result, and the Design Critic checks whether buyers can see why the top offer changed.

DoItWell reports the evidence behind its decisions, what it tested and any limits on verification. Tool access depends on your coding environment. The roles run as responsibilities of one agent.

## What happens when you say “redesign this”?

For substantial design work, the agent must follow the [research-to-design execution playbook](skills/doitwell/references/design-execution.md):

1. Discover the product, users, features, existing screens, technical constraints and DESIGN.md.
2. Research competitors or relevant analogues using suitable tools; open a browser when live evidence is needed.
3. Audit the brand: product name, positioning, logo/wordmark, color, typography and identity; propose researched improvements, create original missing assets when in scope, and preserve established branding until consequential changes are approved.
4. Visually inspect design inspiration by surface: headers, hero, sections, navigation, footer, components, typography, icons, imagery and motion.
5. If the project has no DESIGN.md, research and synthesize an original project-specific design system, create the canonical file, and map it to actual code tokens and components. If it has one, use or extend that authority within scope.
6. Produce a product-specific, page-by-page direction including copy, assets, responsive layouts, motion and component states (buttons, dialogs/popups, notifications, loading, errors, empty states and feedback) before UI implementation.
7. Implement every in-scope page with shared foundations and real functionality.
8. Verify the rendered app using appropriate visual and interaction checks, critique, fix and retest; open a browser when needed. Report sources, route coverage and actual verification limits.

Browser use is conditional, not mandatory for every task: open real references or the running app when live visual or interaction evidence is needed; otherwise use suitable existing evidence or tests. Diagnose failures, fix and retest using the appropriate tools. The skill cannot grant tools or permissions the host has not provided; if access fails, try authorized alternatives and disclose what could not be visually verified. If an agent does not automatically discover installed skills from a plain request, name `$doitwell` or add the persistent project instruction in [project integration](docs/PROJECT_INTEGRATION.md). Do not bypass security audits or install all tools.

### Creative direction

The default standard is the craftsmanship of curated projects on Refero Styles and other design galleries. DoItWell selects specific examples relevant to the product, compares actual renders at similar sizes, addresses visible gaps and shares preview evidence when available. You can supply your own references or leave selection to the agent.

For major redesigns and new landing pages, DoItWell explores three concepts and compares two visual studies when rendering tools are available. It develops the strongest idea through imagery, typography, responsive composition and a useful product interaction. The [visual review](skills/doitwell/references/design-execution.md#4b-creative-direction-and-visual-trials) checks whether the first screen communicates the product and whether the rest of the page earns the visitor's attention.

### Complete landing pages

For landing-page builds and full redesigns, DoItWell plans the whole visitor journey and accounts for all needed sections: navigation, hero, product showcase, value/features, how it works, relevant audiences, authentic proof, pricing or FAQ when appropriate, final CTA and footer. It builds and verifies every included section and avoids fabricated claims, irrelevant filler and hero-only delivery. The section inventory adapts to the product rather than imposing one generic template.

### Microinteraction and visual polish

DoItWell considers 17 practical refinements, including button presses and truthful inline status, safe undo, patient validation, drag snapping, motion continuity, image placeholders, optical alignment, balanced headings, elevation, scroll cues, spacing, number formatting and forgiving input. These are context-sensitive techniques, not a mandatory animation checklist.

### Give DoItWell design references

You can simply say: "Redesign this product using the hierarchy and typography of website A, the navigation of website B, and the motion style of website C." Provide URLs, screenshots, recordings, design files or DESIGN.md documents. DoItWell inspects each accessible reference, records a source-to-surface mapping, reconciles the design principles into one original product-specific design system, builds the in-scope pages and verifies their visual and functional quality. It does not blindly clone or collage unrelated interfaces.

## Four operating modes

DoItWell chooses the workflow based on the task and repository state. You can specify a mode explicitly or let the agent select it.

| Mode | Use when | Deliverables |
|---|---|---|
| [Greenfield](skills/doitwell/references/greenfield.md) | Start a new product, app or standalone site | Product scope, design system, working critical journeys, QA evidence |
| [Redesign](skills/doitwell/references/redesign.md) | Refresh an existing product or experience | Original design direction, migrated components, before/after review and regression checks |
| [Feature development](skills/doitwell/references/feature-development.md) | Add functionality within an existing system | Integrated feature, states, focused tests and resource decisions |
| [Audit and polish](skills/doitwell/references/audit-polish.md) | Inspect or refine an existing experience | Evidence-based findings, severity, fixes when authorized, and verification results |

Audit-only and planning requests remain read-only. Each mode has its own detailed phases, gates, deliverables and acceptance criteria. For mixed requests, the agent sequences only the relevant modes.

### Example prompts

- **Greenfield:** "Use DoItWell in greenfield mode to build my savings app from scratch. Establish a product-specific design direction and implement and test the core journeys."
- **Redesign:** "Use DoItWell in redesign mode to refresh this dashboard without breaking its actual transactions."
- **Feature development:** "Use DoItWell to add a file-upload feature that matches the current design system and handles errors."
- **Audit and polish:** "Audit this checkout with DoItWell. Report evidence and prioritized fixes only; do not edit code."

## The shared workflow

| Step | Agent behavior |
|---|---|
| Research | Read project constraints, inspect existing screens and find relevant catalog entries. |
| Select | Compare a small shortlist against the current stack and existing solutions. |
| Verify | Check official docs, licensing, maintenance, security, cost and platform compatibility. |
| Adapt | Apply the project brand, tokens and component conventions; create an original result. |
| Implement | Wire real functionality, state and interaction, including edge cases. |
| Review | Inspect the rendered result, accessibility, responsiveness and performance. |
| Test | Run relevant checks, fix issues and report actual results. |

## What is inside?

| Category | Examples |
|---|---|
| Agent skills and design critique | Taste, Impeccable, Hallmark, UI UX Pro Max |
| UI components | shadcn/ui, affectUI, React Bits, Aceternity UI |
| Research | Mobbin, Refero Styles, Kage, Minimal Gallery |
| Animation | Motion, Anime.js, Transitions.dev, Illustrated Motion Apps |
| Visual assets | Lucide, Hugeicons, 3Dicons, Paper Shaders, GetLayers AI |
| Brand and typography | Fontshare, Huemint, tweakcn, DESIGNmd |
| Video | Remotion, Jitter, Motion Canvas, Shotreel, Blender |
| Billing and monetization | Senly |
| Quality control | Laws of UX, Checklist Design, Playwright MCP, Chrome DevTools MCP |

## Repository layout

```text
doitwell/
├── README.md
├── MASTER_SKILLS.md
├── AGENTS.md
├── CLAUDE.md
├── GEMINI.md
├── CONTRIBUTING.md
├── .cursor/rules/doitwell.mdc
├── .github/copilot-instructions.md
├── docs/PROJECT_INTEGRATION.md
├── skills/doitwell/
│   ├── SKILL.md
│   └── references/
│       ├── greenfield.md
│       ├── redesign.md
│       ├── feature-development.md
│       ├── audit-polish.md
│       ├── design-execution.md
│       └── MASTER_SKILLS.md  # generated installation snapshot
└── scripts/
    ├── check_catalog.py
    └── install_skill.py
```

## Keep it current

Add new links following [CONTRIBUTING.md](CONTRIBUTING.md). Validate the catalog locally:

```bash
python3 scripts/check_catalog.py --sync  # after editing the canonical catalog
python3 scripts/check_catalog.py         # validate catalog and installed snapshot
```

The checker verifies sequential IDs and duplicate entry names; it does not certify live links or third-party licenses. The initial directory includes provisional matches, an inactive bookmark and one unresolved link. Installing DoItWell installs only the skill files. No catalog dependencies are installed automatically. The catalog is a set of references; linked projects and assets retain their respective licenses. Check the applicable terms before using code or assets, and ask the repository owner before redistribution.
