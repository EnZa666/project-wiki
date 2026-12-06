"""Check that every link to a .md file in a bundle points at a file that exists.

Usage: python check_links.py <bundle folder>
Absolute links (starting with /) resolve from the bundle root.
Relative links resolve from the page that contains them.
"""
import re
import sys
from pathlib import Path


def main(root: Path) -> int:
    missing = []
    for page in sorted(root.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        for match in re.finditer(r"\]\((/[^)#]+\.md)(?:#[^)]*)?\)", text):
            target = root / match.group(1).lstrip("/")
            if not target.is_file():
                missing.append((page.relative_to(root), match.group(1)))
        for match in re.finditer(r"\]\(([^/#)][^)#]*\.md)(?:#[^)]*)?\)", text):
            if re.match(r"[a-z]+://", match.group(1)):
                continue
            target = (page.parent / match.group(1)).resolve()
            if not target.is_file():
                missing.append((page.relative_to(root), match.group(1)))
    for page, target in missing:
        print(f"{page} -> {target}")
    print("ALL OK" if not missing else "BROKEN LINKS FOUND")
    return 1 if missing else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python check_links.py <bundle folder>")
    sys.exit(main(Path(sys.argv[1])))
