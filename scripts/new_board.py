#!/usr/bin/env python3
"""Copy the board template into a project and fill in its title.

Usage:
    python3 new_board.py "<Project> Release Board" <destination.html>

The template is about 30 KB, so this avoids writing the whole page out by
hand just to change one name. It refuses to overwrite an existing file: a
board page that already exists may carry local changes.
"""
import html
import pathlib
import sys

PLACEHOLDER = "{{BOARD_TITLE}}"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    title = " ".join(sys.argv[1].split())
    dest = pathlib.Path(sys.argv[2]).expanduser()
    if not title:
        print("The title is empty.", file=sys.stderr)
        return 2
    if dest.exists():
        print(f"{dest} already exists. Republish that file, or pick another path.", file=sys.stderr)
        return 1
    template = pathlib.Path(__file__).resolve().parent.parent / "assets" / "board.html"
    page = template.read_text(encoding="utf-8")
    if PLACEHOLDER not in page:
        print("The template has no title placeholder.", file=sys.stderr)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(page.replace(PLACEHOLDER, html.escape(title, quote=False)), encoding="utf-8")
    print(f"Wrote {dest} ({title})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
