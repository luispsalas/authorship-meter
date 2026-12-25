#!/usr/bin/env python3
"""Check that the versioned copies of the component can be trusted.

Run it before each commit that touches authorship-meter.js. It checks that:
  1. the current version has its own file, identical to authorship-meter.js;
  2. no versioned file has changed since it was first committed;
  3. the pages in this repo load the current version.

Exit code: 0 all good, 1 a problem was found, 2 the check could not run.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "authorship-meter.js"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args],
                          capture_output=True, check=True).stdout


def main():
    match = re.search(r"const VERSION = '([\d.]+)'", MAIN.read_text())
    if not match:
        print("Could not find VERSION in authorship-meter.js")
        return 2
    version = match.group(1)
    current = ROOT / f"authorship-meter-{version}.js"
    problems = []

    if not current.exists():
        problems.append(f"{current.name} is missing. Copy authorship-meter.js to it.")
    elif current.read_bytes() != MAIN.read_bytes():
        problems.append(f"{current.name} differs from authorship-meter.js. "
                        "If that version is already published, raise VERSION.")

    try:
        for path in sorted(ROOT.glob("authorship-meter-[0-9]*.js")):
            first = git("log", "--diff-filter=A", "--format=%H", "--", path.name).decode().split()
            if first and git("show", f"{first[-1]}:{path.name}") != path.read_bytes():
                problems.append(f"{path.name} changed after it was first committed.")
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"Could not read the git history: {error}")
        return 2

    for page in [ROOT / "index.html", *sorted((ROOT / "declarations").glob("*.html"))]:
        if f'authorship-meter-{version}.js"' not in page.read_text():
            problems.append(f"{page.relative_to(ROOT)} does not load version {version}.")

    print("\n".join(problems) or f"OK: component {version}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
