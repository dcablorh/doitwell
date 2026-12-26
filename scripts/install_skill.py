#!/usr/bin/env python3
"""Export a self-contained DoItWell skill to a new directory."""
import argparse
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", required=True, type=Path, help="New skill directory; will not overwrite existing files")
    args = parser.parse_args()
    dest = args.dest.expanduser().absolute()
    if dest.exists() or dest.is_symlink():
        parser.error(f"Destination already exists: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".doitwell-", dir=dest.parent) as tmp:
        stage = Path(tmp) / "skill"
        stage.mkdir()
        refs = stage / "references"
        refs.mkdir()
        skill_root = ROOT / "skills/doitwell"
        shutil.copyfile(skill_root / "SKILL.md", stage / "SKILL.md")
        for filename in ("greenfield.md", "redesign.md", "feature-development.md", "audit-polish.md", "design-execution.md"):
            shutil.copyfile(skill_root / "references" / filename, refs / filename)
        shutil.copyfile(ROOT / "MASTER_SKILLS.md", refs / "MASTER_SKILLS.md")
        # Reserve the destination without clobbering an existing directory.
        dest.mkdir()
        shutil.copytree(stage, dest, dirs_exist_ok=True)
    print(f"Exported skill, four mode playbooks, design execution playbook and catalog to {dest}. Configure your agent to use that directory.")

if __name__ == "__main__":
    main()
