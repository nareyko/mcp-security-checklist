#!/usr/bin/env python3
"""Fail if the plugin's copy of the checks differs from CHECKLIST.md.

The copy may differ in one way only: "- **MCP09-1** " stands in place of "- [ ] ".
"""
import difflib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "CHECKLIST.md"
COPY = ROOT / "plugin/skills/mcp-security-checklist/references/checklist.md"
EXPECTED = 36


def source_lines():
    """Group headings and checks from CHECKLIST.md, with IDs added."""
    out, group, number = [], None, 0
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        heading = re.match(r"## (MCP\d\d) ", line)
        if heading:
            group, number = heading.group(1), 0
            out.append(line)
        elif line.startswith("## "):
            group = None
        elif group and line.strip():
            if line.startswith("- [ ] "):
                number += 1
                line = f"- **{group}-{number}** " + line[len("- [ ] "):]
            out.append(line)
    return out


def copy_lines():
    """Everything from the first group heading on."""
    lines = COPY.read_text(encoding="utf-8").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("## MCP")), len(lines))
    return [l for l in lines[start:] if l.strip()]


def main():
    want, have = source_lines(), copy_lines()
    count = sum(l.startswith("- **MCP") for l in want)
    if count != EXPECTED:
        print(f"CHECKLIST.md has {count} checks, expected {EXPECTED}. "
              "If this is intended, update the number here and in the plugin texts.")
        return 1
    if want != have:
        print("\n".join(difflib.unified_diff(
            want, have, "CHECKLIST.md (with IDs)", str(COPY.relative_to(ROOT)), lineterm="")))
        return 1
    print(f"OK: {count} checks match.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
