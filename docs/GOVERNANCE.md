# Governance

## Model

Single-maintainer project with open contributions. The maintainer (Michael Stähli) has final merge authority. This is a pragmatic starting point, not a statement of infallibility; if the contributor base grows, co-maintainership per domain (e.g. Romandie cantons) is the intended evolution.

## Decision rights

| Decision | Who |
|---|---|
| Merge/reject data PRs | Maintainer, against SOURCES.md criteria only |
| Schema changes | Maintainer, with an issue for discussion first |
| Methodology changes | Maintainer, documented in METHODOLOGY.md changelog section of the PR |
| Dossier content (analysis) | Maintainer; guest dossiers possible with named authorship |

## Neutrality standard

The Atlas documents; it does not campaign. Concretely:

- Data files contain facts with sources. Adjectives stay out.
- Analysis (dossiers) may draw conclusions, but from the documented data, and counterarguments get stated.
- The Atlas records positions of actors (operators, NGOs, authorities) as positions, attributed, not adopted.

This standard exists because the platform's value depends on being citable by both a canton's energy office and an operator's sustainability team.

## Handling dissent

1. Factual disputes: resolved by source quality (SOURCES.md hierarchy). If sources genuinely conflict, both are recorded (see "Conflicting numbers" in SOURCES.md).
2. Interpretation disputes: belong in the werkstatt (open questions), not in data files. A rejected PR position can be recorded as an `open_questions[]` entry if it names a real uncertainty.
3. Conduct: be professional; the maintainer may close discussions that become campaigns.

## Transparency of the project itself

- All changes are public via git history.
- The maintainer discloses relevant affiliations on the website's about page.
- Funding, if any ever exists, gets disclosed there too.
