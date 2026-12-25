#!/usr/bin/env python3
"""Draw each declaration as an SVG image, for places that cannot run the component.

    python3 tools/make_badges.py              write declarations/<project>.svg
    python3 tools/make_badges.py --check      only check that the images are current
    python3 tools/make_badges.py my/authorship.json     draw another declaration

Run it whenever a declaration changes. Exit code: 0 all good, 1 an image is missing
or out of date, 2 a declaration could not be read.
"""
import argparse
import json
import math
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Keep these the same as in authorship-meter.js.
STAGES = ["conception", "structure", "production", "curation", "verification"]
BANDS = [(1.5, "Human authored"), (2.5, "Human-led, AI-assisted"), (3.5, "Co-created"),
         (4.5, "AI-led, human-directed"), (math.inf, "AI-generated, human-verified")]
PROFILES = {
    "editorial": {"conception": 2, "curation": 2},
    "engineering": {"structure": 2, "verification": 2},
    "creative": {"conception": 2, "production": 2},
}
METHODS = {"self-declared": "Self-declared", "llm-assisted": "LLM-assisted",
           "third-party": "Third-party assessed"}
WIDTH = 460
BAR = WIDTH - 40


def score(decl):
    """Band and AI share, by the same rules as the component."""
    chosen = decl.get("weights", {})
    weights = {**dict.fromkeys(STAGES, 1), **PROFILES.get(chosen.get("profile"), {}), **chosen}
    total = sum(decl["stages"][s]["level"] * weights[s] for s in STAGES)
    composite = total / sum(weights[s] for s in STAGES)
    ai = math.floor((composite - 1) / 4 * 100 + 0.5)
    return next(name for limit, name in BANDS if composite < limit), ai


def plain(name):
    """Drop the optional human: or ai: prefix (SPEC 5.2)."""
    return name.split(":", 1)[1] if name.startswith(("human:", "ai:")) else name


def shorten(text, limit):
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def draw(decl):
    band, ai = score(decl)
    human = 100 - ai
    subject = decl["subject"]
    assessed = "Assessed: not recorded"
    if decl.get("assessed_at"):
        day = date.fromisoformat(decl["assessed_at"])
        assessed = f"Assessed {day:%b} {day.day}, {day.year}"
        if subject.get("updated") and date.fromisoformat(subject["updated"]) > day:
            assessed += " (predates current version)"
    method = METHODS[decl.get("method", "self-declared")]
    facts = [method, shorten(plain(decl.get("declared_by", "")), 24), assessed]
    line = escape(" · ".join(f for f in facts if f))
    name = escape(shorten(subject["name"], 60))
    split = 20 + BAR * human / 100
    label = f"Authorship of {name}: {band}, {human}% human and {ai}% AI. {line}."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} 172" width="{WIDTH}" height="172" role="img" aria-label="{label}">
<title>{label}</title>
<style>
  text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; fill: #1c1c1e }}
  .card {{ fill: #fff; stroke: #e3e3e6 }} .muted {{ fill: #6a6a70 }}
  .hb {{ fill: #2e7d6f }} .ab {{ fill: #6b5bd2 }}
  @media (prefers-color-scheme: dark) {{
    text {{ fill: #ececf1 }} .card {{ fill: #17171a; stroke: #303036 }} .muted {{ fill: #9a9aa3 }}
    .hb {{ fill: #4db6a3 }} .ab {{ fill: #9b8cf0 }}
  }}
</style>
<rect class="card" x=".5" y=".5" width="{WIDTH - 1}" height="171" rx="10"/>
<text class="muted" x="20" y="28" font-size="11">Authorship</text>
<text x="20" y="52" font-size="19" font-weight="600">{band}</text>
<text class="muted" x="20" y="71" font-size="12.5">{name}</text>
<rect class="hb" x="20" y="84" width="{split - 20:g}" height="10"/>
<rect class="ab" x="{split:g}" y="84" width="{20 + BAR - split:g}" height="10"/>
<text class="hb" x="20" y="112" font-size="12.5" font-weight="600">Human {human}%</text>
<text class="ab" x="{WIDTH - 20}" y="112" font-size="12.5" font-weight="600" text-anchor="end">{ai}% AI</text>
<text class="muted" x="20" y="135" font-size="11.5">{line}</text>
<text class="muted" x="20" y="156" font-size="10.5" font-style="italic">A claim by its declarer, not independently verified.</text>
</svg>
"""


def main():
    parser = argparse.ArgumentParser(description="Draw declarations as SVG images.")
    parser.add_argument("files", nargs="*", type=Path, help="declaration files")
    parser.add_argument("--check", action="store_true", help="report, write nothing")
    args = parser.parse_args()
    files = args.files or sorted((ROOT / "declarations").glob("*.json"))
    if not files:
        print("No declarations found.")
        return 2

    status = 0
    for path in files:
        image = path.with_suffix(".svg")
        try:
            svg = draw(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"{path}: could not read it ({type(error).__name__}: {error})")
            status = 2
            continue
        if image.exists() and image.read_text(encoding="utf-8") == svg:
            print(f"{image.name}: current")
        elif args.check:
            print(f"{image.name}: {'out of date' if image.exists() else 'missing'}")
            status = max(status, 1)
        else:
            image.write_text(svg, encoding="utf-8")
            print(f"{image.name}: written")
    return status


if __name__ == "__main__":
    sys.exit(main())
