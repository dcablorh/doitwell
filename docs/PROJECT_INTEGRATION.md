# Use DoItWell in a new or existing project

## Option 1 — Keep a central catalog

Clone DoItWell into a location accessible to your coding agent. Add the following to your project's existing agent instruction file (merge it rather than overwriting existing rules):

```markdown
## Design resource discovery
Before substantial UI design, implementation, redesign or interaction polish,
consult the DoItWell repository at https://github.com/dcablorh/doitwell.
Choose greenfield, redesign, feature development or audit and polish mode.
Read the corresponding playbook from skills/doitwell/SKILL.md and selectively search
MASTER_SKILLS.md. Use only relevant, verified resources; customize to this
project's DESIGN.md and existing stack. Implement real functionality,
review the rendered result, test it, and report limitations.
If the private repository is inaccessible, use an authorized local copy.
```

Provide an absolute or project-relative checkout path if the agent does not have GitHub access. Refresh the checkout with normal Git operations when you want the latest catalog. No automatic updates or credentials are configured by DoItWell.

## Option 2 — Local reference

Copy MASTER_SKILLS.md to your project's resources/ directory and place the complete skill (SKILL.md plus its four referenced playbooks) in a project-local skills directory. In your existing AGENTS.md (or your agent's equivalent), point to those paths explicitly and add the policy above. Keep DESIGN.md specific to the product. Update the copied catalog when the central one changes.

## Option 3 — Portable skill

From the DoItWell checkout:

```bash
python3 scripts/install_skill.py --dest /path/to/agent/skills/doitwell
```

Use a destination supported by your particular agent. The script creates a new folder without overwriting an existing skill. If you are replacing a previous export, retain a backup and export to a new path first. The portable version includes all four mode playbooks and carries its own catalog snapshot. The repository's root catalog remains the canonical source.

## Example prompts

- Create a new Ghanaian savings product with DoItWell in greenfield mode. Define the core journeys and build/test the real requested functionality.

- Improve Sencheq's transaction dashboard using DoItWell. Keep its brand, existing backend and transaction flows. Verify tables, filters, and loading/error states.
- Improve Seeq's mobile onboarding. Study relevant native-compatible patterns and gestures; do not import web-only components.
- Build a cinematic landing page for Pictora using DoItWell. Make the design original, responsive and usable with reduced motion.
- Audit Cursor's tool-execution and confirmation flows using relevant agent-interface references. Test the actual approval and cancellation interactions.

An agent should not perform unrelated design work on a backend-only change or run installation commands solely because they appear in a catalog entry.
