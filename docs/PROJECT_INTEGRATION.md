# Use DoItWell in a new or existing project

## Recommended — install the skill directly

In the project directory, run:

```bash
npx skills add dcablorh/doitwell --skill doitwell
```

For a user-wide installation instead, add `-g`. Select your agent(s) in the CLI. The private repository requires an authorized GitHub account with Git or GitHub CLI authentication (or SSH). See the [README](../README.md) for troubleshooting and update commands. No manual clone or Python setup is needed.

The installed skill includes all four mode playbooks, the design execution playbook and a catalog snapshot. To refresh it, run `npx skills update doitwell -p` for a project install or `npx skills update doitwell -g` for a global install.

Ask the agent to use DoItWell, or merge the following into an existing project instruction file if you want persistent guidance:

```markdown
## Design resource discovery
For any substantial new design, redesign, UI refresh, or DESIGN.md implementation,
use the installed DoItWell skill even if I do not name it explicitly.
Choose the appropriate mode and read its playbook and design-execution.md.
Before major UI edits, inspect the product, research competitors, audit product
naming and brand identity (name, logo, palette, typography, voice), and visually inspect
relevant references with a browser when needed; plan each in-scope route, copy, asset,
component and motion. If DESIGN.md is absent, synthesize and create an original
canonical system before implementation; implement shared tokens, variants and
all applicable loading, error, empty, modal and notification states. If present,
respect it and extend within scope. Propose weak-brand improvements and create
original missing identity assets when in scope; get approval for consequential
renaming or established brand replacement. Record evidence and genuine limitations. Search the latest authorized
MASTER_SKILLS.md or the bundled snapshot. Reuse existing resources; access and
install only what is required using official docs, skill installers, registries,
package managers, MCP or targeted file retrieval. Clone only as a last resort.
Adapt resources to the product's DESIGN.md, implement all in-scope routes with real
functionality, verify the rendered app with suitable checks (browser when needed), critique, fix, retest and report limitations. Audit-only and planning requests remain read-only.
```

## Optional — manual offline export

Contributors with an authorized checkout can export a portable copy:

```bash
python3 scripts/install_skill.py --dest /path/to/agent/skills/doitwell
```

Use an agent-supported directory that does not exist yet. The export contains all four mode playbooks, the shared design execution playbook and the canonical catalog at export time. For manual updates, export to a new path before replacing an existing copy. The root catalog on GitHub remains canonical.

## Example prompts

- Redesign my product using these three references: use the first for visual hierarchy and typography, the second for navigation and component interactions, and the third for motion. Inspect each reference, map its contribution, synthesize one original design system and implement all in-scope pages and states.

- Create a new Ghanaian savings product with DoItWell in greenfield mode. Define the core journeys and build/test the real requested functionality.

- Improve Sencheq's transaction dashboard using DoItWell. Keep its brand, existing backend and transaction flows. Verify tables, filters, and loading/error states.
- Improve Seeq's mobile onboarding. Study relevant native-compatible patterns and gestures; do not import web-only components.
- Build a cinematic landing page for Pictora using DoItWell. Make the design original, responsive and usable with reduced motion.
- Audit Cursor's tool-execution and confirmation flows using relevant agent-interface references. Test the actual approval and cancellation interactions.

An agent should not perform unrelated design work on a backend-only change or run installation commands solely because they appear in a catalog entry.
