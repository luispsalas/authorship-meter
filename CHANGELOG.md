# Changelog

All notable changes to the Authorship Meter — the format spec, the component, and
the schema — are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Version numbers track the
**spec version** (see [SPEC.md](SPEC.md) §12): a major bump is a change that silently
alters an existing declaration's headline (the stage set, the level→share mapping, or
the band boundaries); everything else is minor or patch.

## [Unreleased]

Adoption and tooling changes since v1.1, not yet a version bump — no change to the
spec, schema, or level→share mapping.

### Added
- `tools/make_badges.py` draws each declaration as an SVG image at a fixed address, so a
  README can show the reading without a copy that goes out of date (INTEGRATION §5).
- SPEC §5.2: optional `human:` and `ai:` prefixes in `declared_by` and `tools`. The
  component shows the name without the prefix, and the schema refuses a model as declarer.
- **Versioned component files**, starting with `authorship-meter-1.2.1.js`, for pages
  that need a component that does not change. `tools/check_component.py` checks that a
  published version is never edited. INTEGRATION §2 explains when to pin.
- `tools/check_drift.py` and INTEGRATION §7: a reminder, run by hand or on a schedule,
  that a project has changed since its declaration was assessed.
- SPEC §11.5 compares the format with IBM's AI Attribution Toolkit.
- SPEC §10 says a declaration is not evidence of understanding, and §11.2 cites recent
  measurements of how watermark detection fails in both directions.
- SPEC §7 cites C2PA's rule that a removal from a file's record must itself be recorded.
- SPEC §4.3 explains what the percentage means and answers the case against
  percentages made by a W3C community group.
- SPEC §11.4 and INTEGRATION §5a cover the group's `ai-disclosure` HTML tag: how it
  differs from a declaration, why its value cannot be derived from a reading, and
  where to put it.
- SPEC §6.4 and ASSESSMENT cover the case where the assessing model also made the work,
  and tell it to ask whether the declarer checked the work or only approved it.
- `subject.version` is defined as the state assessed, never the commit that adds the
  declaration.
- INTEGRATION's page template says what the project is and links to it, and its worked
  example now describes the adoption that shipped.
- `INTEGRATION.md` — guide for adding the meter to an existing project: where the
  live widget can and cannot run (a GitHub-rendered README strips `<script>`), link
  vs. vendor, and a worked example.
- `declarations/` hosting pattern — declarations for external projects can be hosted
  on the meter's own site (`declarations/<project>.{html,json}`) instead of inside
  the consuming app's build. First used for `live-visuals`.
- `feedback/` — field reports from real integrations, starting with
  `live-visuals-integration.md`.

- SPEC §11 now covers watermarking/detection and regulatory compliance alongside
  C2PA, split into 11.1–11.3. Two new "what this is not" entries: not a watermark
  or detector, not a regulatory compliance mechanism.
- README's illustrative example graphic (`assets/authorship-example.svg`) — a
  single mocked-up reading (band, share bar, five per-stage indicators) so a
  first-time reader sees what a declaration looks like before reading the
  explanation.
- README's short glossary distinguishing disclosure, detection, watermark,
  C2PA-style provenance, "assessed vs. validated," and regulatory compliance.

### Changed
- The README's example picture and the social preview said 50/50, but the stages they show
  work out to 60% human and 40% AI. Both now say so.
- The component asks the server whether the declaration changed on every load, so a
  browser no longer shows an old reading from its own cache.
- The hosted declaration pages for current projects say what each project is and link to
  the meter.
- "About this scale" link (`METER_HOME`) now points at the repository rather than the
  Pages demo gallery, so it lands on the scale's definition.
- The demo and the hosted declaration pages load a versioned component file. This
  replaces the `?v=…` query they used to avoid stale copies.
- README restructured: "What this is not" now follows "Why it matters" directly (its
  natural counterpart), and "Add it to your project" absorbed "Getting a declaration
  assessed" into one three-step flow (assess → confirm → publish the badge).
- README's opening line no longer claims to be "honest" — that's not something a
  format can assert about itself. It's now grounded in method: a structured,
  LLM-assisted assessment against published criteria.

## [1.2.0] — 2026-12-24

One optional field that links a declaration to file-level provenance. Additive: every
v1.0 and v1.1 declaration keeps its reading and its validity.

### Added
- **`subject.c2pa_manifests`** (SPEC §11.1): a list of links to the C2PA records of
  files in the work, each with a required SHA-256 and an optional label. It never
  affects the reading, and the component does not verify it.
- The component lists these links in the expanded breakdown as "File credentials (not
  checked here)".
- `examples/credentials.json`, an illustrative declaration that uses the field.

### Changed
- SPEC §11 describes C2PA's AI disclosure assertion, which can state one level of human
  oversight per file. The earlier text said a file record could not say whether a
  person directed the tool.
- SPEC's header no longer says the component and schema implement v1.0.

## [1.1.0] — 2026-08-04

Provenance, validity, and a revision model — what a public claim needs. Additive:
a v1.0 declaration still renders. It is simply not *valid* under §6.3 until it carries
`assessed_at` and `subject.version`. No change to the stage set, level→share mapping,
or band boundaries.

### Added
- **Provenance & validity** (SPEC §6): `assessed_at` and `subject.version` (both
  required once `version: "1.1"`), plus optional `subject.source`, `subject.updated`,
  and `history`. Validity defined as **scoped · current · sourced**.
- **Method, declarer, and assessed date surfaced on every rendered instance** — never
  buried in expandable detail. Method is the primary trust signal.
- **Two links** on each meter: a constant "About this scale" (the framework) and a
  per-instance "How this was assessed" (from `subject.source`).
- **Staleness detection**: when `subject.updated` postdates `assessed_at`, the
  component shows a warning instead of a confident stale number.
- **Revision model** (SPEC §7): a declaration describes the work as it currently
  stands; material change triggers re-assessment. Includes the material-change table.
- **Placement & communication standard** (SPEC §8): an intro-line reference plus the
  full meter at the foot of the content.
- Principle 6 (good-faith, traceable claims); `llm-assisted` as the encouraged
  first-stage default.
- Schema: conditional `if/then` requiring the new fields only for `version: "1.1"`,
  so v1.0 declarations still validate. `stale.json` example added to exercise the
  staleness banner.

### Changed
- Schema `version` enum accepts `"1.0"` and `"1.1"`.

## [1.0.1] — 2026-08-01

### Fixed
- "Hide breakdown" did nothing on full (non-compact) meters — the open state was
  re-derived from the `open` attribute each render, but the default-open state was not
  backed by the attribute, so toggling could only ever add it. Open/closed is now
  tracked as internal state.

### Changed
- Human share is shown alongside AI share everywhere (complementary to 100%,
  color-matched), so an unfamiliar reader needn't subtract.
- README: "What this is not" moved to follow "The model"; human sign-off rule
  emboldened; "Why" tightened.

## [1.0.0] — 2026-07-30

Initial public release.

### Added
- The format: five stages (Conception · Structure · Production · Curation ·
  Verification), five ordinal levels, composite → band mapping, the verification
  ceiling (verification may never be level 5).
- `authorship-meter.js` — dependency-free custom element with `compact` / `open`
  modes.
- `SPEC.md`, `ASSESSMENT.md` (LLM assessment instructions), `authorship.schema.json`,
  a demo `index.html`, and example declarations.
- Published to GitHub Pages.
