# Integration Guide

How to add the Authorship Meter to an existing project. Read [SPEC.md](SPEC.md)
first if you haven't — this assumes the stage/level model, §6 provenance, and §8
placement standard.

This guide is generic. A worked example against a real repo
([live-visuals](https://github.com/luispsalas/live-visuals)) follows in §6.

---

## 1. Where the live widget can and can't run

The component (`authorship-meter.js`) is a custom element — it needs `<script>` to
execute. Two common surfaces silently can't run it:

- **GitHub-rendered Markdown** (a repo's `README.md` as GitHub displays it) —
  GitHub sanitizes `<script>` tags out of rendered Markdown. A `<authorship-meter>`
  tag pasted into a README renders as nothing.
- **Any other sanitized viewer** — most Markdown renderers, some CMSs, anywhere
  user content is shown but scripts are stripped for safety.

**Where it does run:** a real HTML page — a GitHub Pages deploy, any static site,
any page you control the `<head>` of.

**Consequence for placement:** if the project's readable "content" is a README,
the live meter needs a *separate HTML page* to live on, and the README links out
to it rather than embedding it. Don't hardcode the current reading (band, %) as
text in the README — that number will drift the next time the declaration is
re-assessed (§7), and a stale hardcoded number is exactly the failure the meter
exists to prevent. Link to the live page; let it be the single source of truth.

---

## 2. Link the component, don't vendor it (for now)

Three ways to load the component:

- **Link** to the published copy: `https://luispsalas.github.io/authorship-meter/authorship-meter.js`
- **Pin** a version: `https://luispsalas.github.io/authorship-meter/authorship-meter-1.2.2.js`
- **Vendor** a copy into the consuming repo.

**Recommendation while the spec is pre-1.0-stable: link.** Fixes and improvements
(like the v1.1 provenance work) land automatically in every project that links,
with no manual resync. The tradeoff is a live external dependency — if that URL
ever moves or the component ships a breaking change, linked pages are affected
immediately.

**Pin when a page must not change without you.** A versioned file is never edited after
it is published, so the page keeps the same component until you change the address. The
cost is that fixes and new fields do not arrive by themselves. Vendoring adds one thing
to that: the page no longer depends on this site being up.

**How long an update takes.** GitHub Pages lets browsers keep a file for ten minutes, so
a linked page can show the old component for that long. Since component 1.2.1, the
browser checks with the server for a newer declaration on every load.

---

## 3. Write the declaration — don't guess it

`authorship.json` must be produced by running [ASSESSMENT.md](ASSESSMENT.md)
against an actual account of how the project was made — who had the idea, who
structured it, who produced it, who edited it, who verified it, in what order.
**Not** by reading the finished code or README and inferring backward; ASSESSMENT.md
is explicit that an unsourced declaration is worse than none.

Practically: open a session with [ASSESSMENT.md](ASSESSMENT.md) loaded, in the
target repo, with its real history available (git log, the author's own account of
the build), and let it produce the JSON. `method: llm-assisted` is the encouraged
default (SPEC §1, principle 6) — the model assesses, the author confirms or
contests before it ships.

Required from v1.1 on (SPEC §6.3): `assessed_at` and `subject.version`. The version is
a commit SHA, a semver or a date, and it names the state of the work that was assessed.
Do not use the commit that adds the declaration.
Recommended: `subject.source` (the repo, so the declaration link in §6.2 resolves).

---

## 3a. Recommended standard — host the declaration, reference it (the "badge" model)

Established across the first adoptions (live-visuals, ai-governance-scorecard and
applied-ai-concepts, Aug 2026). Treat the declaration as an **independent, hosted artifact** — like a
Credly badge — that the project *references*, rather than embedding the widget in
the product. This keeps the declaration in one place (no drift), keeps built apps
untouched, and works the same for a repo whose only face is a README.

**Where the declaration lives:** on the meter's own site, not in the consuming repo.
```
authorship-meter/declarations/<project>.json   ← the declaration (single source of truth)
authorship-meter/declarations/<project>.html   ← the "badge" page: renders the meter + a back-link
authorship-meter/declarations/<project>.svg    ← a picture of the reading, for READMEs (§5)
```
Served at `https://luispsalas.github.io/authorship-meter/declarations/<project>.html`.

**How the project references it — two touchpoints, both links, nothing embedded:**
1. **README** — an intro line near the top and an `## Authorship` section at the foot,
   both pointing at the hosted badge page (see §5).
2. **The product itself** — a single unobtrusive reference link (e.g. in the footer)
   to the same badge page. Not the full widget.

**Do not** duplicate `authorship.json` into the consuming repo, and **do not** hardcode
the reading (band or %) in README or product text — link to the badge page and let it
be the one source of truth (it re-renders live from the JSON; a hardcoded number goes
stale, the exact failure the meter exists to prevent).

The embed-in-product approach in §4 below remains valid for a standalone content page
that *is* the deliverable, but the hosted-badge model above is the default.

---

## 4. Files to add (embed-in-product variant)

For a project with a real HTML surface (a built site, a Pages deploy, any static
host):

| File | Purpose |
|---|---|
| `authorship.json` | The declaration (§3). Wherever it's fetchable relative to the page that embeds it. |
| A page hosting `<authorship-meter src="authorship.json">` | Either the project's existing content page (§8 placement: intro line + meter at the foot), or — if the readable surface is a sanitized README — a small dedicated page (§1). |

Minimal dedicated-page shell:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Authorship — <project name></title>
  <script src="https://luispsalas.github.io/authorship-meter/authorship-meter.js" defer></script>
</head>
<body>
  <h1>Authorship of <project name></h1>
  <p><One line saying what the project is.> <a href="<link to the work>">Open the project</a>.</p>
  <p>How it was made, by stage, using the
    <a href="https://github.com/luispsalas/authorship-meter">Authorship Meter</a>.</p>
  <authorship-meter src="authorship.json"></authorship-meter>
</body>
</html>
```

The component renders its own provenance row (method, declarer, "Assessed <date>")
and both links (§6.2) — nothing else needs to be built by hand.

---

## 5. README placement (SPEC §8, adapted for sanitized Markdown)

**Intro line**, near the top, linking to an in-page anchor:

```markdown
This piece carries an [Authorship Meter](#authorship) declaration — human/AI
contribution, disclosed by stage.
```

**Bottom section**, under that anchor — since the live widget can't run here,
describe it and link out rather than embed it:

```markdown
## Authorship

This project publishes a live [Authorship Meter](https://github.com/luispsalas/authorship-meter)
declaration — how much came from a human vs. an AI model, by process stage.

**[View the current declaration →](<url to the dedicated page>)**

Self-assessed by the author (with LLM assistance) and re-issued whenever the
project changes materially.
```

### A picture of the reading

A README can also show the reading as an image.
[`tools/make_badges.py`](tools/make_badges.py) draws one from each declaration, and the
file sits beside it at an address that does not change:

```markdown
[![Authorship Meter reading for <project>](https://luispsalas.github.io/authorship-meter/declarations/<project>.svg)](https://luispsalas.github.io/authorship-meter/declarations/<project>.html)
```

- **Link to the hosted image** instead of copying it into your repo. When the declaration
  is re-assessed and the image regenerated, every page that links to it follows. GitHub
  keeps its own copy of images, so a README can take a while to catch up.
- **Leave the reading out of the alt text,** because that text will not update.
- **Run `python3 tools/make_badges.py --check` before publishing.** It fails if a
  declaration changed and its image did not.
- **For a declaration you host yourself,** run
  `python3 tools/make_badges.py path/to/authorship.json`. The image is written next to it.

---

## 5a. Optional: the `ai-disclosure` HTML tag

A page can also carry the machine-readable tag proposed by a
[W3C Community Group](https://www.w3.org/community/reports/ai-content-disclosure/CG-FINAL-ai-content-disclosure-20261009/).
It describes the page's text only, so choose its value separately from the meter
([SPEC §11.4](SPEC.md#114-the-ai-disclosure-html-tag)).

If one value fits all the text on the page, put a single tag in the `<head>`:

```html
<meta name="ai-disclosure" content="ai-assisted">
```

If parts of the page differ, mark each part:

```html
<article ai-disclosure="human-only">…</article>
<aside ai-disclosure="ai-assisted">…</aside>
```

- **The meter's own notes are text too.** With `method: "llm-assisted"`, a model
  drafted them. A page-wide `human-only` would cover them and be wrong, so mark the
  `<article>` instead. Marking the `<authorship-meter>` element has no effect on the
  notes, because they sit in a shadow root and the tag's rules do not look past it.
- **Nothing may read it yet.** The report does not claim browser support, and an HTML
  validator may reject the new attribute.
- **Keep it current.** An AI edit made after your review makes `ai-assisted` untrue
  until someone reviews the text again.

---

## 6. Worked example — live-visuals

[live-visuals](https://github.com/luispsalas/live-visuals) is a Vite app deployed to
GitHub Pages. It was the first project to adopt the meter, in August 2026.

- **Where the declaration lives:** on the meter's own site, as
  [`declarations/live-visuals.html`](https://luispsalas.github.io/authorship-meter/declarations/live-visuals.html)
  and its `.json` file (§3a). A first attempt put both files in the app's `public/`
  directory, so the authorship page shipped inside the app's own deployment. That
  was reverted the same day.
- **What the project carries:** a line near the top of its README and an
  `## Authorship` section near the foot. Both lead to the hosted page.
- **`subject.type`:** `"code"`, because the work is the application, even though people
  open it at a web address.
- **`subject.version`:** `09c047c`, the commit that was assessed. The commits that added
  the README section came later and are not part of what the declaration describes.
- **What still goes stale:** the README also shows a static image of the reading, which
  has to be made again after each re-assessment.

The [field report](feedback/live-visuals-integration.md) covers what worked and what
caused friction.

---

## 7. Optional: notice when the work has moved on

A declaration goes out of date when the work changes in a way that would move a level
(SPEC §7). No script can judge that, but it can count what changed and remind you to
look. [`tools/check_drift.py`](tools/check_drift.py) compares `subject.version` with the
current commit. Copy it into your project and run it there:

```bash
python3 tools/check_drift.py https://luispsalas.github.io/authorship-meter/declarations/<project>.json
```

It needs `subject.version` to contain a commit, a tag or a date. To run it on GitHub
each month:

```yaml
name: Authorship check
on:
  schedule:
    - cron: "0 9 1 * *"
  workflow_dispatch:
permissions:
  contents: read
jobs:
  drift:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - run: python3 tools/check_drift.py <declaration URL> --max-lines 2000 -- src docs
```

- **Choose the limit for your project.** With `--max-lines`, the job fails above that
  number, and GitHub reports the failure. Without it, the script only reports.
- **Name the folders that hold the work,** after `--`. Lock files and build output would
  inflate the count.
- **A failure is a question.** If no level would move, raise the limit and keep the
  declaration as it is.
- **Avoid running it on every pull request.** Most changes do not affect a declaration,
  and a check that fails all the time gets ignored.
