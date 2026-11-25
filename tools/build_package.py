#!/usr/bin/env python3
"""Rebuild dist/<skill-name>.skill from this repo.

Usage:
    python3 tools/build_package.py

A .skill file is a zip with one top folder named after the skill. It holds
what Claude needs to run the skill and leaves out what only matters on
GitHub: the README, the tests, this tools folder and the package itself.
Needs nothing beyond Python 3.
"""
import fnmatch
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEFT_OUT_AT_ROOT = {"README.md", "dist", "evals", "tools"}
LEFT_OUT_ANYWHERE = {"__pycache__", "node_modules"}


def left_out(rel: pathlib.PurePath) -> bool:
    parts = rel.parts
    return (
        parts[0] in LEFT_OUT_AT_ROOT
        or any(p.startswith(".") for p in parts)
        or any(p in LEFT_OUT_ANYWHERE for p in parts)
        or fnmatch.fnmatch(rel.name, "*.pyc")
    )


def main() -> int:
    skill_md = ROOT / "SKILL.md"
    if not skill_md.is_file():
        print(f"No SKILL.md in {ROOT}.", file=sys.stderr)
        return 1
    match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", skill_md.read_text(encoding="utf-8"), re.M)
    if not match:
        print("SKILL.md has no `name:` line in its frontmatter.", file=sys.stderr)
        return 1
    name = match.group(1)

    files = sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and not left_out(p.relative_to(ROOT))
    )
    out = ROOT / "dist" / f"{name}.skill"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            # A fixed date, so the package only changes when its contents do.
            info = zipfile.ZipInfo(f"{name}/{p.relative_to(ROOT).as_posix()}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes())

    print(f"Wrote {out.relative_to(ROOT)} ({len(files)} files):")
    for p in files:
        print(f"  {p.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
