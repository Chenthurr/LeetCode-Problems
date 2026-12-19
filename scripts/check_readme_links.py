"""Validate that generated README links point to existing solution directories."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
LINK_PATTERN = re.compile(r"https://github\\.com/Chenthurr/LeetCode-Problems/tree/(main|master)/([^\\s)]+)")


def find_broken_links(readme_text: str, root: Path = ROOT) -> list[str]:
    broken = []
    for match in LINK_PATTERN.finditer(readme_text):
        branch, relative_path = match.groups()
        target = root / relative_path
        if branch != "main" or not target.is_dir():
            broken.append(match.group(0))
    return broken


def main() -> int:
    broken = find_broken_links(README.read_text(encoding="utf-8"))
    if broken:
        print("Invalid solution links:")
        for link in broken:
            print(f"- {link}")
        return 1
    print("README solution links are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
