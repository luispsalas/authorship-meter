#!/usr/bin/env python3
"""Report how much a project changed since its declaration was assessed.

Run it inside the project's git repository:

  python3 check_drift.py <declaration.json or URL> [--max-lines N] [-- PATH ...]

It compares `subject.version` in the declaration with the current commit. The
number of changed lines does not say whether a level moved. It tells you when to
ask that question (SPEC.md section 7).

Exit code: 0 reported, 1 more than --max-lines changed, 2 could not be determined.
"""
import argparse
import json
import re
import subprocess
import sys


def git(*args):
    done = subprocess.run(["git", *args], capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 else None


def load(source):
    if source.startswith(("https://", "http://")):
        # curl uses the system's certificates, which some Python installs lack
        done = subprocess.run(["curl", "-fsSL", "--max-time", "30", "--", source],
                              capture_output=True, text=True)
        if done.returncode != 0:
            raise OSError(done.stderr.strip() or "download failed")
        return json.loads(done.stdout)
    with open(source, encoding="utf-8") as file:
        return json.load(file)


def find_commit(version):
    """Turn a SHA, a tag, or a date (alone or inside a longer label) into a commit."""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", version):
        return git("rev-list", "-1", f"--before={version}T23:59:59", "HEAD") or None
    for name in [version, *re.findall(r"\b[0-9a-f]{7,40}\b", version), *version.split()]:
        if name.startswith("-"):
            continue
        commit = git("rev-parse", "--verify", "--quiet", f"{name}^{{commit}}")
        if commit:
            return commit
    return None


def main():
    parser = argparse.ArgumentParser(description="Report changes since a declaration was assessed.")
    parser.add_argument("declaration")
    parser.add_argument("--max-lines", type=int, help="fail when more lines than this changed")
    parser.add_argument("paths", nargs="*", help="limit the count to these paths")
    args = parser.parse_args()

    try:
        version = load(args.declaration)["subject"]["version"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not read subject.version from {args.declaration}: {error!r}")
        return 2

    commit = find_commit(version)
    if not commit:
        print(f'Could not find "{version}" in this repository. '
              "In a CI job, check that the full history was fetched.")
        return 2

    for path in args.paths:
        if not git("log", "-1", "--format=%H", "--", path):
            print(f'"{path}" has never existed in this repository. Check the spelling.')
            return 2

    stat = git("diff", "--numstat", commit, "HEAD", "--", *args.paths)
    if stat is None:
        print("git diff failed. Check the paths.")
        return 2

    rows = [line.split("\t") for line in stat.splitlines()]
    lines = sum(int(n) for row in rows for n in row[:2] if n != "-")
    message = f'{lines} lines in {len(rows)} files changed since "{version}" was assessed.'
    if args.max_lines is not None and lines > args.max_lines:
        print(message + " Would any stage level move by 1 or more? If so, assess the work again.")
        return 1
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
