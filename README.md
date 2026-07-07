# Swiss Data Center Atlas (working title)

A public, source-backed knowledge base on data centers in Switzerland: facilities, cantonal regulation, stakeholders, and the system-level questions behind them (electricity, grid connection, waste heat, water, transparency).

Two products, one data foundation:

- **Atlas (observatory):** curated, citable facts. Every claim carries a source and a review date.
- **Werkstatt (workshop):** open questions and discourse. Explicitly unfinished.

Both are generated from the structured data in `data/`. Nothing factual lives only in prose.

## Repository layout

```
data/
  facilities/      one YAML file per data center (threshold: > 5 MW IT load, publicly documented)
  cantons/         one YAML file per canton (26 files, tiered depth: base | extended | dossier)
  stakeholders/    operators, utilities, authorities, associations, NGOs
  references.yaml  external authoritative data layers (reference, do not replicate)
docs/
  METHODOLOGY.md   scope, thresholds, review cycle, disclosure pattern
  DEFINITIONS.md   taxonomies and terms (bilingual DE/EN), incl. provenance
  SOURCES.md       what counts as a source, citation format, licensing
  CONTRIBUTING.md  how to contribute, PR checklist
  GOVERNANCE.md    maintainer model, decision rights, dissent handling
schemas/
  content.config.ts  Zod schemas (Astro content collections); CI gate for all data
scripts/
  check_staleness.py  lists entries with last_reviewed older than 9 months
  validate.py         lightweight local YAML validation (pre-CI)
```

## Principles

1. **Reference, do not replicate.** Grid expansion, thermal networks, broadband coverage and national statistics are maintained by others (Swissgrid, BFE, EnergieSchweiz, BAKOM). We link and contextualize; see `data/references.yaml`.
2. **Non-disclosure is a data point.** Fields like water use and power sourcing use an explicit `disclosure` state (`published | not_published | unknown`). The share of non-published values is itself a published metric.
3. **Location precision is deliberately coarse.** Municipality level only; no addresses.
4. **Visible gaps invite contribution.** Cantons carry a `tier` field; `base` means skeleton only, and the site displays it that way.

## Languages

- Repository working language: **English** (schemas, docs, commit messages).
- Content note fields are bilingual: `note_de` / `note_en` (site renders DE and EN; FR fields can be added later, contributions from FR/IT speaking cantons welcome in any national language, English is preferred though).
- Long-form dossiers on the website are written in one language with an abstract in the other.

## Licensing

- Data and text content: CC BY 4.0 (attribution required).
- Code (schemas, scripts): MIT.

Third-party content keeps its own license; AlgorithmWatch CH research is CC BY 4.0 and marked as such where used.

## Status

Pre-launch scaffold. Maintenance budget is deliberately capped (quarterly review, see `docs/METHODOLOGY.md`); scope grows through contributors, not maintainer heroics.
