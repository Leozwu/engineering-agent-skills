"""Install individual skill directories without merging unrelated files."""

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

from validate import NAMES, ROOT, validate


def identical(source, target):
    paths = set(source.rglob("*"))
    if len(paths) != len(list(target.rglob("*"))):
        return False
    for path in paths:
        other = target / path.relative_to(source)
        if other.is_symlink() or path.is_dir() != other.is_dir():
            return False
        if path.is_file() and (not other.is_file() or path.read_bytes() != other.read_bytes()):
            return False
    return True


def install():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--dest", type=Path, default=Path.home() / ".agents/skills")
    parser.add_argument("--dry-run", action="store_true", help="show actions without writing")
    parser.add_argument("--backup", action="store_true", help="save differing folders before replacing")
    parser.add_argument("skills", nargs="*", help="default to all of " + ", ".join(NAMES))
    args = parser.parse_args()
    selected = list(dict.fromkeys(args.skills or NAMES))
    if not set(selected).issubset(NAMES):
        parser.error("choose skills from " + ", ".join(NAMES))
    dest = args.dest.expanduser().resolve()
    source = ROOT / "skills"
    if dest == source or source in dest.parents or dest in ROOT.parents or dest == ROOT:
        parser.error("choose a destination separate from the source skills")
    if dest.exists() and not dest.is_dir():
        parser.error(f"expected a directory at {dest}")

    # Check every selected path before creating directories or moving local edits.
    pending = []
    conflicts = []
    for name in selected:
        validate(source / name)
        target = dest / name
        if target.is_symlink() or (target.exists() and not target.is_dir()):
            conflicts.append(f"Refusing to replace file or symlink {target}")
            continue
        exists = target.exists()
        if exists and identical(source / name, target):
            print(f"Unchanged {target}")
            continue
        if exists and not args.backup:
            conflicts.append(f"Conflict at {target}. Review local edits or use --backup.")
            continue
        print("Back up and replace" if exists else "Install", target)
        pending.append((target, exists))
    if conflicts:
        sys.exit("\n".join(conflicts))
    if args.dry_run or not pending:
        return

    dest.mkdir(parents=True, exist_ok=True)
    saved = None
    with tempfile.TemporaryDirectory(dir=dest, prefix=".staging-") as temp:
        for target, _ in pending:
            shutil.copytree(source / target.name, Path(temp) / target.name)
        for target, exists in pending:
            if target.is_symlink() or target.exists() != exists:
                sys.exit(f"Destination changed during installation at {target}")
            if exists:
                if saved is None:
                    saved = Path(tempfile.mkdtemp(dir=dest.parent, prefix="engineering-skills-backup-"))
                    print(f"Original directories saved under {saved}", flush=True)
                target.rename(saved / target.name)
            try:
                (Path(temp) / target.name).rename(target)
            except OSError:
                if exists and not target.exists() and not target.is_symlink():
                    (saved / target.name).rename(target)
                raise


if __name__ == "__main__":
    try:
        install()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
