#!/usr/bin/env python3
"""Check this collection's flat frontmatter and quoted interface fields offline."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("design-two-pager", "empirical-research", "repo-engineering-workflow")


def validate(folder):
    for path in (folder, *folder.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"unexpected symlink {path}")

    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    header = re.fullmatch(
        r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n(.+)",
        text, re.DOTALL,
    )
    if not header:
        raise ValueError("expected a name, single-line description and body")
    name, description, body = header.groups()
    if name != folder.name or len(name) > 64:
        raise ValueError("name must match directory and fit 64 characters")
    if (not description.strip() or len(description) > 1024
            or re.search(r"[<>]|: | #", description) or not description[0].isalpha()):
        raise ValueError("expected a plain YAML description of 1 to 1024 characters")
    if not body.lstrip().startswith("# ") or "[TODO" in text:
        raise ValueError("expected a title and completed instructions")

    lines = (folder / "agents/openai.yaml").read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "interface:":
        raise ValueError("missing interface")
    fields = {}
    for line in lines[1:]:
        match = re.fullmatch(r'  ([a-z_]+): (".*")', line)
        if not match or match[1] in fields:
            raise ValueError("expected unique, double-quoted interface fields")
        fields[match[1]] = json.loads(match[2])
    if fields.keys() != {"display_name", "short_description", "default_prompt"}:
        raise ValueError("incomplete or unexpected interface fields")
    if not fields["display_name"].strip() or not 25 <= len(fields["short_description"]) <= 64:
        raise ValueError("check the display name and short description")
    if not re.search(r"\$" + re.escape(name) + r"(?![\w-])", fields["default_prompt"]):
        raise ValueError("prompt must reference $" + name)


def main():
    failed = False
    for name in NAMES:
        try:
            validate(ROOT / "skills" / name)
            print(f"OK  {name}")
        except (OSError, ValueError) as exc:
            print(f"ERROR  {name}  {exc}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
