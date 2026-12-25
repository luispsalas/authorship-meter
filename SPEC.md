# Authorship Meter — Specification v1.2

A disclosure format for describing how a piece of work was made: what a human
contributed, what an AI contributed, and at which point in the process.

The meter is **ball-park by design**. It answers "roughly how was this made?" — not
"exactly how many words did the model write?"

> **v1.2 adds** one optional field, `subject.c2pa_manifests`, which points from a
> declaration to the signed file records (C2PA) of the work's files (§11.1). Every
> v1.0 and v1.1 declaration keeps its reading and its validity.
>
> **v1.1 added** the provenance and validity a public claim needs: when it was
> assessed, who claims it, how it was arrived at, and which version of the work it
> describes. It also added the placement standard and the revision model. Neither
> release changes the stage set, the level→share mapping, or the band boundaries.
> The component and `authorship.schema.json` implement v1.2.

---

## 1. Design principles

1. **Ordinal, not continuous.** Contributions are declared as one of five named
   levels per stage. Percentages look precise; the underlying judgment is not.
2. **Derived rendering.** The visual bar is computed from the declared levels via a
   fixed, published mapping. Nobody tunes a number until it looks flattering.
3. **Stages, not a single blob.** "Human idea, AI production" is the interesting
   case. A one-dimensional split cannot express it.
4. **Disclosure, not defense.** The format exists to describe process honestly. It
   is not a quality mark and confers no endorsement.
5. **Legible in three seconds.** The headline band and bar must communicate without
   the reader learning the scheme first. Detail is progressive.
6. **Good-faith declaration, traceable claim.** The format cannot enforce truth; it
   makes a claim legible, sourced, and dated so that dishonesty is *visible* and the
   claim is *accountable*. It assumes honesty and clarity from the human actor and
   is built so that assumption can be checked. In the first stage of adoption the
   encouraged default is an **LLM-produced assessment** (`method: llm-assisted`)
   that the human confirms or contests — an outside assessor blunts the
   self-crediting bias inherent in pure self-declaration.

---

## 2. The five stages

| Stage | Question it answers |
|---|---|
| **Conception** | Whose idea, thesis, or angle is this? |
| **Structure** | Who decided the architecture, outline, or composition? |
| **Production** | Who made the artifact itself — prose, code, pixels, audio? |
| **Curation** | Who selected, cut, revised, and shaped the result? |
| **Verification** | Who fact-checked, tested, and signed off? |

Stages are ordered by process, not importance. All five are declared; none may be
omitted.

---

## 3. The five levels

Each stage takes exactly one level.

| Level | Name | Meaning |
|---|---|---|
| **1** | Human only | No AI involvement in this stage. |
| **2** | Human-led, AI-assisted | Human drives; AI suggests, drafts fragments, or accelerates. |
| **3** | Co-created | Neither party's contribution dominates; the result is genuinely mixed. |
| **4** | AI-led, human-directed | AI produces the substance; human sets direction and constraints. |
| **5** | AI-generated | AI produced this stage; human involvement is limited to accepting it. |

### 3.1 Rule — verification ceiling

**Someone has to be accountable for checking the work.** There's no "fully AI"
option here — a person always signs off, so Verification never reaches level 5. Work
with no human verification step cannot use this meter.

Level 4 on verification is permitted but should be rare — it means automated checks
did the work and a human set them up.

---

## 4. Composite and rendering

```
composite = Σ(level × weight) / Σ(weight)
ai_share  = (composite − 1) / 4 × 100
```

Weights default to `1` for every stage and may be overridden per project type
(see §9). The bar renders `ai_share` on the right, the remainder on the left.

### 4.1 Level → share (single stage)

Human and AI share are complementary and always sum to 100%. **Both are surfaced to
the reader**, color-matched to the bar; neither end of the scale is privileged.
An unfamiliar reader should never have to subtract to learn the human side, and
showing AI share alone reads as advocacy rather than disclosure.

| Level | Human share | AI share |
|---|---|---|
| 1 | 100% | 0% |
| 2 | 75% | 25% |
| 3 | 50% | 50% |
| 4 | 25% | 75% |
| 5 | 0% | 100% |

### 4.2 Composite → band label

| Composite | Band |
|---|---|
| 1.0 – 1.49 | **Human authored** |
| 1.5 – 2.49 | **Human-led, AI-assisted** |
| 2.5 – 3.49 | **Co-created** |
| 3.5 – 4.49 | **AI-led, human-directed** |
| 4.5 – 5.0 | **AI-generated, human-verified** |

The band is the headline. The bar is the texture. The stage rows are the evidence.

### 4.3 What the percentage means

The percentage is a drawing of the five declared levels. It is not a measurement of
the work, and it does not count words, lines or hours.

A W3C community group considered a percentage of AI authorship for its own HTML
disclosure format and [decided against it](https://www.w3.org/community/reports/ai-content-disclosure/CG-FINAL-ai-content-disclosure-20261009/#disclosure-values).
Its reason was that a consistent measure needs an agreed numerator (what counts as
AI-authored) and an agreed denominator (what is being measured). That objection is
sound, and this format does not claim to have solved it. It avoids the problem by
never asking anyone for a percentage. The declarer picks a named level for each
stage, and the formula above turns those levels into a bar.

Two consequences follow:

- **The number is coarse.** With equal weights it moves in steps of 5 points, and
  moving one stage by one level moves it by one step. A difference that small
  between two works says very little.
- **The number is easy to misread on its own.** "60% AI" sounds like a share of the
  text. Give the band with it, and link to the stage rows.

---

## 5. Declaration format

A declaration is a JSON object, conventionally `authorship.json`, validated against
[`authorship.schema.json`](authorship.schema.json).

```json
{
  "version": "1.1",
  "subject": {
    "name": "AI Metrics Catalog",
    "type": "site",
    "url": "https://example.org/catalog/",
    "source": "https://github.com/example/ai-metrics-catalog",
    "version": "2026-06-18",
    "updated": "2026-06-18"
  },
  "assessed_at": "2026-06-18",
  "stages": {
    "conception":   { "level": 1, "note": "Taxonomy and layer model defined by the author." },
    "structure":    { "level": 2, "note": "Card schema drafted by author, refined with AI." },
    "production":   { "level": 4, "note": "HTML/CSS/JS generated to spec, reviewed per file." },
    "curation":     { "level": 2, "note": "Every metric row selected and edited by hand." },
    "verification": { "level": 2, "note": "Author verified formulas and tool references." }
  },
  "tools": ["Claude Opus 5"],
  "declared_by": "Luis Salas",
  "method": "llm-assisted"
}
```

### 5.1 Fields

| Field | Required | Notes |
|---|---|---|
| `version` | yes | Spec version this declaration follows. |
| `subject.name` | yes | What is being described. |
| `subject.type` | yes | `article` · `site` · `code` · `video` · `audio` · `image` · `deck` · `dataset` · `other` |
| `subject.url` | no | Canonical location of the work (where a reader finds it). |
| `subject.source` | recommended | Where the work and its declaration live — repo or project page. The per-instance "source of the effort" (§6.2). |
| `subject.version` | **yes (v1.1)** | The state of the work this declaration describes — a git SHA, semver, or date. Use the state that was assessed, not the commit that adds the declaration. Makes the claim *scoped*. |
| `subject.updated` | no | When the work was last materially changed. Enables staleness detection (§6.3). |
| `subject.c2pa_manifests` | no (v1.2) | Links to the C2PA records of files in this work, each with `url`, `sha256` and an optional `label` (§11.1). |
| `assessed_at` | **yes (v1.1)** | ISO date the declaration was made or last revised. Makes the claim *current*. Do not confuse with `subject.date`/`updated`, which are about the work. |
| `stages` | yes | All five stages, each with a `level` (1–5) and optional `note`. |
| `weights` | no | Per-stage overrides. Omit for equal weighting. |
| `tools` | no | Models or tools materially involved. |
| `declared_by` | recommended | Who made this declaration — the accountable owner. |
| `method` | recommended | `self-declared` · `llm-assisted` · `third-party`. The trust tier; surface it, never bury it (§6.1). |
| `history` | no | Prior declarations, newest first — each an object with at least `assessed_at`, `band` (or `composite`), and `reason` (§7). |

Notes are short — one sentence. They are the difference between a badge and a
disclosure, so they carry most of the format's credibility.

> `subject.date` from v1.0 (date the work was completed) remains valid and is
> subsumed by `subject.version`/`subject.updated`; keep it if useful, but
> `assessed_at` — the date of the *assessment* — is the field that governs validity.

### 5.2 Naming people and models (optional)

Two prefixes let software tell a person from a model without guessing from the name.
They are adapted from the `by` field in Google Cloud's
[Open Knowledge Format v0.2](https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals/).

| Prefix | Use it for | Example |
|---|---|---|
| `human:` | A person, in `declared_by` | `human:Luis Salas` |
| `ai:` | A model, in `tools` | `ai:claude-opus-5` |

- After `ai:`, use the identifier the provider publishes for the model, since product
  names change and are written in several ways.
- Tools that are not models, such as an editor, take no prefix.
- `declared_by` cannot start with `ai:`. A model can draft an assessment, and a person
  has to answer for it (§6.1).
- The component shows the name without the prefix. Plain names stay valid.

---

## 6. Provenance and validity

A declaration is a public claim. To be trustworthy it must say what it is about,
who is making it, and on what basis — and it must be able to admit when it has gone
out of date.

### 6.1 What every instance must surface

Awareness and sourcing are not optional metadata; they are part of the disclosure.
Every rendered meter must show, without the reader digging:

- **The reading** — band label, bar, and dual Human/AI share (§4).
- **Method** — `self-declared` / `llm-assisted` / `third-party`. This is the single
  most important trust signal, because self-declaration carries a known upward-human
  bias. It is shown, not hidden.
- **Declarer** — `declared_by`. A claim with an owner is accountable; an anonymous
  one is not.
- **Date** — `assessed_at`, labelled **"Assessed"** (see §6.4 on wording).
- **Two links** (§6.2).
- **A standing note** that the claim is the declarer's and is not endorsed by the
  meter (the one-line form of §10).

### 6.2 The two links — method and declaration

A meter instance carries two distinct provenances; collapsing them into one link
loses the accountability half.

1. **Method link** — *what does this scale mean?* Points at the Authorship Meter
   standard (this repository). It is **constant on every meter** and is rendered by
   the component itself; it does not belong in each declaration file. Surface as
   e.g. "About this scale ↗".
2. **Declaration link** — *who says this about this work, and can I inspect the
   claim?* Points at `subject.source` — where the work and its `authorship.json`
   live, ideally under version control so the claim has a history. This is the
   per-instance accountability anchor. Surface as e.g. "How this was assessed ↗".

### 6.3 Validity

A declaration is **valid** when it is:

1. **Scoped** — it states which version of the work it describes (`subject.version`).
2. **Current** — no material change to the work since `assessed_at` (§7).
3. **Sourced** — it was derived from an account of how the work was made, not
   inferred from the finished artifact (`method` records how; a sourced account is
   what `ASSESSMENT.md` requires).

**Staleness detection:** if `subject.updated` is later than `assessed_at`, the work
changed after it was last assessed. The component should render "declaration
predates the current version" rather than a confidently stale number. A meter that
can admit it is out of date is more trustworthy than one that cannot.

### 6.4 Assessed, not validated

`assessed_at` is the date the declaration was *made or revised by its declarer* — it
is **not** a date on which anyone independently validated the claim. Label it
"Assessed", never "Validated." Reserve the language of validation for a genuine
third-party review (`method: third-party`). Calling a self- or LLM-assisted
declaration "validated" overclaims — precisely the drift this format exists to
prevent.

**When the assessor also made the work.** In agentic projects the model that writes the
declaration is often the model that did the production. It is then no outside assessor,
and it may describe its own part as larger or tidier than it was. The person's
confirmation carries more weight in that case. Check each stage note against what you
remember deciding, changing and checking yourself.

---

## 7. Revision model

Work keeps moving after it is declared. Without a rule, every declaration silently
decays into a false statement.

**Governing rule:** *a declaration describes the work as it currently stands, not
the history of how it got there.* On material change the work is re-assessed and the
declaration is replaced. The past lives in version control (and optionally in
`history`), not in the badge. (Averaging contributions across revisions is rejected:
it requires weighting each revision by size, which is unreproducible — the same
failure that ruled out raw percentages.)

C2PA protects the past of a file in a similar way. Information can be removed from a
file's earlier record, but the new record must list what was removed, and the log of
actions cannot be removed at all
([C2PA 2.5, "Redaction of Assertions"](https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html#_redaction_of_assertions)).
A replaced declaration deserves the same care: the old one stays findable.

**Material change — triggers re-assessment:**

| Re-assess | Do not re-assess |
|---|---|
| Substantial content added, removed, or rewritten | Typos, formatting, link fixes |
| Thesis or direction changed | Restyling, dependency bumps |
| A new production pass by either party | Republishing unchanged content |
| Verification performed for the first time | — |

**Operational test:** *would any stage level move by ≥ 1?* If yes, re-assess and
bump `assessed_at` (and `subject.version`). If keeping history, prepend the prior
declaration to `history` with a `reason`.

**A consequence worth expecting:** as an author revises and verifies their own work,
its declaration moves *toward human* over time. The meter rewards continued human
involvement rather than freezing a launch-day snapshot.

---

## 8. Placement and communication standard

How a meter is placed is part of the disclosure. This is the standard for the
author's own **HTML** content (repositories, pages); it is a recommendation for
anyone else.

**Minimum standard — two touchpoints, non-invasive:**

1. **Intro reference line** — one plain-language sentence in the introductory
   section, linking down to the meter. It sets expectation early without disrupting
   the content. Template:

   > *This piece carries an [Authorship Meter](#authorship) declaration — human/AI
   > contribution, disclosed by stage.*

2. **The meter at the foot of the content** — the full widget rendered under an
   `#authorship` anchor, so the intro line jumps to it. This keeps the disclosure
   present but out of the way of the work itself.

The meter's own two links (§6.2) carry the reader onward — to the method and to the
declaration source. Nothing else is required in the body.

**Non-HTML surfaces** (decks, PDFs, printed matter) cannot run the component and
need a static text form of the declaration. This is **out of scope for v1.1** and
under review — see the project backlog. First-stage adoption targets HTML repos and
pages.

---

## 9. Weight profiles

Equal weighting is the default and should be preferred. Profiles exist for cases
where a stage genuinely matters more to how the work is judged.

| Profile | Conception | Structure | Production | Curation | Verification |
|---|---|---|---|---|---|
| `equal` (default) | 1 | 1 | 1 | 1 | 1 |
| `editorial` | 2 | 1 | 1 | 2 | 1 |
| `engineering` | 1 | 2 | 1 | 1 | 2 |
| `creative` | 2 | 1 | 2 | 1 | 1 |

A declaration using a non-default profile must say so, because it changes the
headline. Custom weights are permitted; undisclosed custom weights are not.

---

## 10. What this format is not

- **Not a quality signal.** A human-authored work is not thereby good.
- **Not a licensing or copyright claim.** Authorship for legal purposes is a
  separate question this format does not attempt to answer.
- **Not a validation.** A declaration is a claim by its declarer. `method` records
  how it was arrived at; `assessed_at` records when. Neither proves it true (§6.4).
- **Not a token count.** Where a real countable quantity exists (lines of code,
  say), report it in a note. Do not convert it into a level and call it measured.
- **Not a watermark or a detector.** It doesn't scan an artifact and output a
  probability. It's a structured assessment — usually LLM-produced against the
  criteria in `ASSESSMENT.md`, then confirmed by a human — not a machine signal
  extracted from the content itself (§11.2).
- **Not evidence of understanding.** A declaration says how a work was made. It does
  not show that the declarer understands the work or could do it unaided. In a
  [four-year interview study](https://arxiv.org/abs/2612.09002) (preprint) of 21
  university teachers in China, disclosure statements and process logs helped at first.
  By the last year, teachers reported that students were using several models to write,
  check and revise, and that those records no longer showed what a student knew.
- **Not a regulatory compliance mechanism.** It does not satisfy the EU AI Act's
  Article 50 or equivalent transparency mandates — those require a machine-embedded,
  provider-side mark, and a declaration under this format is a voluntary,
  self-authored disclosure instead. It addresses transparency and accountability at
  a process level regulation doesn't reach; it is not a substitute for the
  compliance mechanism itself (§11.3).

---

## 11. Relationship to other schemes and regulation

### 11.1 File-level provenance (C2PA)

The declaration is intended to be compatible with, not a replacement for,
provenance standards that operate at the file level (C2PA Content Credentials and
similar). Those record *what happened to a file*; this records *how a work was
made*.

The two can overlap. Since version 2.4, C2PA has an optional AI disclosure
assertion with a human oversight level (`fully_autonomous`, `prompt_guided` or
`human_validated`). It gives one value for a file. It does not separate the five
stages or say how the work was shared between person and model.

**Linking the two.** A file's C2PA record is easily lost when the file is re-saved
or re-uploaded. A declaration can point at the record with
`subject.c2pa_manifests`:

```json
"c2pa_manifests": [
  {
    "url": "https://example.org/credentials/hero.png.c2pa",
    "sha256": "cdc3d754f580bc4142cee3f7ed77b8fdc74d1718fdee5c37c862115e9372a890",
    "label": "Hero image"
  }
]
```

- `url` is either a standalone manifest store (`.c2pa`) or a file that embeds one.
  Point at a stable copy. A page or file that changes often breaks its hash on
  every edit.
- `sha256` is required. It is the hash of the bytes served at `url`, in lowercase
  hex. If it no longer matches, those bytes are not the ones declared, which is
  what happens when a file is edited or its record is stripped.
- `label` says which part of the work the file is.

Three rules keep the link honest:

1. **It never changes the reading.** No level, share or band is derived from it.
2. **It is not verification.** The component shows the links without checking the
   hash, the signature or the signer. Use a C2PA validator for that.
3. **Its absence means nothing.** Most works have no C2PA record.

A C2PA record can carry personal details such as a name or a location. Read it
before linking to it.

### 11.2 Watermarking and detection

AI providers are increasingly embedding machine-detectable signals into their
output — an invisible statistical mark in generated text, a signed provenance chain
on generated files — so that a system can check whether content passed through a
specific model. This is **detection**, and it answers a different question than
this format does:

- **Detection** — *"did this artifact pass through model X?"* Narrow, objective,
  machine-checked, per-artifact, and specific to one provider's tooling. It cannot
  say what proportion of the work a tool produced or at which stage. A detector
  can't distinguish "the model wrote a paragraph" from "the model proofread one,"
  and it says nothing at all about Conception, Structure, or Curation. A signed file
  record may state a level of human oversight (§11.1), but only as one value for the
  whole file.
- **Disclosure** (this format) — *"how was this work made, by whom, at which stage,
  to what degree?"* Broad, human-declared, structured across five stages, and
  tool-agnostic.

The two are **complementary, not competing**. A detection hit can *corroborate*
part of a declaration — for example, confirming a specific tool was involved in
Production — but it cannot replace the process account a declaration provides, and
its absence proves nothing (a person may have used a tool that leaves no detectable
signal, or edited the output past the point of detection). A mark can also be lost on
the way: in [tests of speech watermarks](https://arxiv.org/abs/2612.29798) (preprint),
the audio coding on one kind of phone route removed most marks of acceptable quality.

A hit is not proof either. [An audit of seven published text-watermark
rules](https://arxiv.org/abs/2612.29805) (preprint) ran them on writing from before AI
chatbots. One rule wrongly flagged about one program in fifty and one essay in a
hundred, against a stated rate of one in seven hundred. The authors advise treating a
flag as a reason to review. The same applies here: a flag is a reason to ask about a
declaration, and does not overturn it.

Where both exist for the
same work, treat detection as objective, per-artifact evidence and the declaration
as the human-declared narrative that gives it context.

### 11.3 Not regulatory compliance

Provider-side watermarking exists substantially to satisfy transparency regulation
(the EU AI Act's Article 50 and similar). That is compliance infrastructure
implemented by an AI provider on its own output, embedded at generation time. A
declaration under this format is different in kind: it is voluntary, self-authored,
and produced after the fact by the work's creator. **It does not satisfy Article 50
or equivalent obligations, and should never be represented as doing so.** What it
does is address transparency and accountability at a process level — whose idea,
who structured it, who checked it — that regulation aimed at marking AI output does
not reach.

### 11.4 The `ai-disclosure` HTML tag

[AI Content Disclosure for HTML](https://www.w3.org/community/reports/ai-content-disclosure/CG-FINAL-ai-content-disclosure-20261009/)
is a W3C Community Group report from October 2026. It is not a W3C Standard. It lets
a page declare, for software to read, how AI was involved in its text:

| Value | Meaning |
|---|---|
| `human-only` | No generative AI was involved in producing the text. |
| `ai-assisted` | AI was involved, and a person reviewed the resulting text before publication. |
| `ai-autonomous` | AI was involved, and the text was published without human review. |

A page can carry both the tag and a declaration. They cover different things: the tag
describes the text on a page, and a declaration describes how a whole work was made.

**Do not derive the tag from a meter reading.** Two differences make that unsafe:

- **Scope.** Using AI for a page's HTML, CSS or JavaScript does not count for the tag.
  A site whose code was generated can score high on Production and still be
  `human-only` if a person wrote all of its text.
- **Review.** `ai-assisted` states that a person examined the final text. A
  Verification level does not say that. At level 4, automated checks did the
  verifying and the declarer read the checks.

Answer the tag's own two questions instead. Was generative AI involved in producing
the text? If so, did a person review the result before publication? If you do not
know, leave the tag out. [INTEGRATION.md](INTEGRATION.md#5a-optional-the-ai-disclosure-html-tag)
shows where to put it.

### 11.5 IBM's AI Attribution Toolkit

The [AI Attribution Toolkit](https://aiattribution.github.io/) from IBM Research is the
closest format to this one. It is in beta. A short form produces a one-line statement
such as "AIA Primarily AI, New content, Human-initiated, Reviewed", inspired by
Creative Commons licenses. It builds on
[a survey of 155 knowledge workers](https://doi.org/10.1145/3706598.3713522), who gave
AI different amounts of credit depending on the type of contribution, its size and who
took the initiative.

| | AI Attribution Toolkit | Authorship Meter |
|---|---|---|
| **How much was AI** | One value of five, for the whole work | A level for each of five stages, combined into one reading |
| **What AI did** | Style edits, content edits or new content | Shown by the stage, with a note for each |
| **Who started it** | Human or AI | Not recorded as a field. Conception covers whose idea it was |
| **Human review** | Reviewed or not reviewed | Four levels, since a person always signs off (§3.1) |
| **How it is decided** | The author picks from a list | Assessed against written criteria, then confirmed by the author |
| **Form** | Text or image that can be pasted anywhere | A data file with a date and version, shown by a component |

The toolkit is quicker and works in print. The meter asks for more and records why each
level was chosen. A work can carry both. Fill in each one separately, since the
categories do not map onto each other.

---

## 12. Versioning

The spec is versioned independently of the component. A declaration states the spec
version it follows.

- **Major bump** — a change that silently alters an existing declaration's headline:
  adding or removing a stage, changing the level→share mapping, or moving band
  boundaries. None of these happened in v1.1.
- **Minor bump (v1.1 → v1.2)** — additive: the optional `subject.c2pa_manifests`. A
  declaration needs `version: "1.2"` only if it uses that field.
- **No bump: the name prefixes (§5.2)**. They are a way of writing two text fields that
  already existed, so they work in a declaration of any version.
- **Minor bump (v1.0 → v1.1)** — additive: new fields (`assessed_at`,
  `subject.version`, `subject.source`, `subject.updated`, `history`), the provenance
  and placement standards, and the revision model. A v1.0 declaration still renders;
  it simply is not *valid* under §6.3 until it carries `assessed_at` and
  `subject.version`.
