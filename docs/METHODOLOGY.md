# Methodology

## Scope

- **Facilities:** data centers in Switzerland with more than 5 MW IT load (existing or planned) that are publicly documented. Server rooms and small enterprise DCs (AWEL category D) are out of scope: not enumerable, not maintainable.
- **Cantons:** all 26, with tiered depth (see below).
- **Time frame:** developments from 2023 onward; the AWEL report "Rechenzentren" (Aug 2023) serves as the analytical baseline.

## Canton tiers

| Tier | Meaning | Minimum content |
|---|---|---|
| `base` | Skeleton. Existence acknowledged, regulation unverified. | id, tier, `regulation_level: unverified`, last_reviewed |
| `extended` | Regulation verified, key politics captured. | rules[] or explicit MuKEn statement, politics[] |
| `dossier` | Curated analysis exists on the website. | extended + prose dossier |

`regulation_level: unverified` is an honest default, not a placeholder to hide. The map displays tier and verification state; gaps are invitations.

## Disclosure pattern

Fields that operators may withhold (`water_use`, `power_sourcing`, `pue`) carry a `disclosure` state:

- `published` – value or verifiable statement publicly available (cite it)
- `not_published` – asked for or expected, but not made public
- `unknown` – nobody has checked yet

Do not conflate `not_published` and `unknown`. The aggregate share of `not_published` entries is a headline metric of the Atlas (transparency gap).

## Location policy

Municipality-level precision only (`location_precision: municipality`). No street addresses, no coordinates beyond municipality centroids, even when publicly known. Rationale: security sensitivities, and address precision adds maintenance cost without analytical value.

## Sources and claims

Every factual field traces to at least one entry in `sources[]` with an `accessed` date. See `SOURCES.md` for the hierarchy (official > operator > quality media) and citation rules. Claims without a source do not get merged.

## Review cycle

Quarterly, budget-capped (target: under 4 hours mandatory work):

1. Run `scripts/check_staleness.py` (flags `last_reviewed` older than 9 months). ~15 min
2. Facility sweep: press scan, update status/MW fields. ~60-90 min
3. Canton check: **trigger-based**, not exhaustive. Only cantons with news alerts or open revisions (tracked in `politics[]`). ~30 min
4. Review and merge contributions. ~30 min

If mandatory work regularly exceeds 4 hours, reduce scope (raise the MW threshold) rather than lowering quality.

## External data: reference, do not replicate

Grid expansion (Swissgrid), national electricity statistics (BFE/HSLU), thermal network registries (EnergieSchweiz, cantonal GIS), broadband coverage (BAKOM): these are maintained by institutions with mandates and budgets. The Atlas links and contextualizes them via `data/references.yaml`. Copying their numbers into our data files creates staleness liabilities we cannot service.

## Known limitations

- The facility inventory is incomplete by construction (public documentation only) and states this prominently.
- Figures reported by operators are reproduced with attribution, not independently verified.
- Media-reported consumption shares vary widely (e.g. 3.6% vs. 7% for 2024); where numbers conflict, the Atlas privileges the methodologically documented source (BFE/HSLU survey) and notes the conflict.
