# Contributing

Thank you for adding eyes to this. Many eyes see more than two.

## What you can contribute

- **Corrections:** a number changed, a project advanced, a law passed. Smallest and most valuable contribution.
- **New facilities:** > 5 MW IT load, publicly documented (see `docs/METHODOLOGY.md`).
- **Canton upgrades:** move a canton from `unverified` to a verified `regulation_level` by checking its energy legislation, or from `base` to `extended` by adding rules and politics. This is the most needed contribution type.
- **Open questions:** add to `open_questions[]` of a facility, or answer one (with a source).
- **Translations:** `note_fr` fields, French/Italian terms in DEFINITIONS.md.

Contributions are welcome in English, German, French, or Italian. Repository working language is English, but do not let language stop you; maintainers will help translate.

## How

1. Fork, edit the YAML file(s) under `data/`, open a pull request. One topic per PR.
2. No GitHub? Open an issue with your information and source, or use the contact form on the website. Maintainers will enter it.

## PR checklist

- [ ] Every changed factual field has a source in `sources[]` with `accessed` date (see `docs/SOURCES.md`)
- [ ] `last_reviewed` updated on every touched file
- [ ] Location stays at municipality precision (no addresses, no coordinates)
- [ ] `disclosure` states used correctly (`not_published` only if actively checked)
- [ ] `scripts/validate.py` passes locally
- [ ] Opinion and analysis go to dossier/werkstatt proposals, not into data files

## Review

The maintainer reviews contributions at least quarterly; corrections of factual errors faster. Review criteria are source quality and schema validity, not agreement with any position. See `docs/GOVERNANCE.md` for how disagreements are handled.
