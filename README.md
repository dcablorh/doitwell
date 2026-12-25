# DoItWell

**A living design and development resource hub for AI coding agents.**

DoItWell helps an agent discover relevant resources, evaluate their usefulness, customize them to your product, implement working interfaces, and verify the result. It is a curated knowledge base and workflow, not an application or a package that installs every library.

## Start here

- [Master resource catalog](MASTER_SKILLS.md) — 167 numbered resources in the initial release, including agent skills, inspiration, UI components, motion, icons, visual assets and testing tools.
- [Design Resource Discovery skill](skills/design-resource-discovery/SKILL.md) — the agent's step-by-step research, selection, adaptation and verification process.
- [Agent instructions](AGENTS.md) — the rules to consult before substantive frontend changes.
- [Project integration](docs/PROJECT_INTEGRATION.md) — instructions for bringing DoItWell into any codebase.

## Quick start

Clone this private repository using an authorized GitHub account:

```bash
git clone https://github.com/dcablorh/doitwell.git
cd doitwell
```

Ask your coding agent:

> Use DoItWell's Design Resource Discovery skill and MASTER_SKILLS.md before implementing this feature. Select only relevant resources, verify their documentation and licenses, customize the result to our DESIGN.md, then implement and test it.

For a standalone skill package, run:

```bash
python3 scripts/install_skill.py --dest ./exported-skills/design-resource-discovery
```

The destination must not already exist. Place the exported skill in your agent's supported skill location or give the agent the path explicitly. It contains the workflow and a snapshot of the catalog; refresh it when the canonical catalog changes.

## The workflow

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
| Video | Remotion, Jitter, Motion Canvas, Shotreel |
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
├── skills/design-resource-discovery/SKILL.md
└── scripts/
    ├── check_catalog.py
    └── install_skill.py
```

## Keep it current

Add new links following [CONTRIBUTING.md](CONTRIBUTING.md). Validate the catalog locally:

```bash
python3 scripts/check_catalog.py
```

The checker verifies sequential IDs and duplicate entry names; it does not certify live links or third-party licenses. The initial directory includes provisional matches, an inactive bookmark and one unresolved link. No third-party tools are installed by this repository. The catalog is a set of references; linked projects and assets retain their respective licenses. Check the applicable terms before using code or assets, and ask the repository owner before redistribution.
