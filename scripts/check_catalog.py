#!/usr/bin/env python3
"""Check the catalog's structural integrity without fetching any URLs."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", nargs="?", type=Path, default=ROOT / "MASTER_SKILLS.md")
    args = parser.parse_args()
    text = args.catalog.read_text(encoding="utf-8")
    entries = re.findall(r"^### (\d{3,}) — (.+)$", text, re.M)
    ids = [int(number) for number, _ in entries]
    names = [name.strip().casefold() for _, name in entries]
    if not entries or ids != list(range(1, len(entries) + 1)):
        raise SystemExit("Missing, duplicate, or out-of-order catalog IDs")
    if len(names) != len(set(names)):
        raise SystemExit("Duplicate entry names")
    totals = re.findall(r"\*\*Current directory total:\*\* (\d+) numbered resources", text)
    if not totals or int(totals[-1]) != len(entries):
        raise SystemExit("Current directory total does not match entry count")
    print(f"Catalog valid: {len(entries)} sequential entries. Live links were not tested.")

if __name__ == "__main__":
    main()
