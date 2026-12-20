#!/usr/bin/env python3
"""Copy skills from this repository to where Claude Code finds them.

python install.py                          all skills, for every project
python install.py better-compact           only the named ones
python install.py --project PATH           into PATH/.claude/skills instead
python install.py --list                   what is here and what is installed
python install.py --force better-compact   replace a copy that differs
"""

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "skills"


def available():
    return sorted(p.parent.name for p in SOURCE.glob("*/SKILL.md"))


def contents(folder):
    return {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in folder.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }


def is_link(path):
    # isjunction exists from Python 3.12 on
    return path.is_symlink() or getattr(os.path, "isjunction", lambda _: False)(path)


def state(name, target):
    installed = target / name
    if is_link(installed):
        return "a link"
    if not installed.exists():
        return "not installed"
    if not installed.is_dir():
        return "not a folder"
    return "up to date" if contents(installed) == contents(SOURCE / name) else "differs"


def copy(name, target):
    target.mkdir(parents=True, exist_ok=True)
    # Copied next to the target first, so a failed copy leaves the old one whole
    with tempfile.TemporaryDirectory(prefix=".install-", dir=target) as scratch:
        new = Path(scratch) / name
        shutil.copytree(SOURCE / name, new, ignore=shutil.ignore_patterns("__pycache__"))
        installed = target / name
        if installed.exists():
            installed.rename(Path(scratch) / "old")
        new.rename(installed)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("names", nargs="*", metavar="skill")
    parser.add_argument("--project", type=Path, metavar="PATH")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    unknown = sorted(set(args.names) - set(available()))
    if unknown:
        parser.error(f"no such skill: {', '.join(unknown)} (here: {', '.join(available())})")

    if args.project:
        if not args.project.is_dir():
            parser.error(f"no such folder: {args.project}")
        target = args.project.resolve() / ".claude" / "skills"
    else:
        config = os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"
        target = Path(config) / "skills"

    print(target)
    refused = False
    for name in args.names or available():
        found = state(name, target)
        if args.list or found == "up to date":
            print(f"  {name}: {found}")
        elif found == "not installed" or (found == "differs" and args.force):
            copy(name, target)
            print(f"  {name}: {'replaced' if found == 'differs' else 'installed'}")
        elif found == "differs":
            refused = True
            print(f"  {name}: differs from this repository, --force replaces it")
        else:
            refused = True
            print(f"  {name}: left alone, the target is {found}")
    return 1 if refused else 0


if __name__ == "__main__":
    sys.exit(main())
