"""Check that every concept page has frontmatter with a non-empty type.

Usage: python validate_frontmatter.py <bundle folder>
Pages named index.md or log.md are exempt.
"""
import re
import sys
from pathlib import Path

EXEMPT = {"index.md", "log.md"}


def main(root: Path) -> int:
    problems = []
    for page in sorted(root.rglob("*.md")):
        if page.name in EXEMPT:
            continue
        text = page.read_text(encoding="utf-8")
        match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.DOTALL)
        if not match:
            problems.append(f"MISSING FRONTMATTER: {page.relative_to(root)}")
            continue
        type_line = re.search(r"^type:\s*(.+?)\s*$", match.group(1), re.MULTILINE)
        if not type_line or not type_line.group(1).strip("\"'"):
            problems.append(f"MISSING type: {page.relative_to(root)}")
    for line in problems:
        print(line)
    print("ALL OK" if not problems else "ISSUES FOUND")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python validate_frontmatter.py <bundle folder>")
    sys.exit(main(Path(sys.argv[1])))
