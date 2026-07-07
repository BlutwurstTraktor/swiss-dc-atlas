# Definitions

Bilingual (EN/DE). French equivalents can be added as a third column via PR; contributions welcome.

## Facility categories

**Provenance:** taxonomy by T. Dehmel in the AWEL report "Rechenzentren" (Canton Zurich, Aug 2023, ch. 6.2). The report itself states these categories are **not a generally accepted standard**; they were created to make responsibility structures explicit. We adopt them because the central question of this Atlas (who can act on efficiency and waste heat) is a question of who controls the hardware, and this taxonomy encodes exactly that.

| Code | EN | DE | IT load | Controls hardware? |
|---|---|---|---|---|
| `colo_global` (A) | Global colocation DC | Globales Colocation-RZ | > 8 MW | No (customers do) |
| `colo_local` (B) | Local colocation DC | Lokales Colocation-RZ | 0.5–8 MW | No (customers do) |
| `enterprise_large` (C) | Large enterprise DC | Grosses Enterprise-RZ | > 0.5 MW | Yes |
| `enterprise_small` (D) | Small enterprise DC / server room | Kleines Enterprise-RZ / Serverraum | < 0.5 MW | Yes (out of Atlas scope) |

**Mapping to other taxonomies** (use when reading external studies):

- *Eicher+Pauli / EnergieSchweiz 2023* segments by electricity consumption: "Rechenzentren-Dienstleister" ≈ A+B; "Firmeninterne RZ (Grossverbraucher)" ≈ C; "Firmeninterne RZ und Serverräume" / "KMU-Serverräume" ≈ D.
- *EU EED (2023/1791)*: reporting obligations apply to DCs > 500 kW IT demand ≈ categories A, B, C.
- *Uptime Institute Tiers (I–IV)*: availability classes, **not** size classes. A Tier III facility can be any category. Do not use Tier as a size proxy.

## Facility status

| Value | EN | DE |
|---|---|---|
| `operating` | In operation | In Betrieb |
| `under_construction` | Under construction (incl. staged expansion) | Im Bau (inkl. etappierter Ausbau) |
| `planned` | Publicly announced, not yet building | Geplant (öffentlich angekündigt) |
| `blocked` | Halted by objections, litigation or politics | Blockiert (Einsprachen, Politik) |
| `decommissioned` | Shut down | Stillgelegt |

## Waste heat reuse status (`heat_reuse.status`)

| Value | Meaning |
|---|---|
| `none` | No reuse and no agreement; includes cases where only feasibility studies exist |
| `offer_obligation` | Legal duty to offer heat exists (e.g. ZH § 30a Abs. 2 BBV I), no taker yet |
| `agreed` | Contract or published agreement with a heat network operator |
| `operating` | Heat is being delivered |
| `unknown` | Not yet researched |

Note the asymmetry this encodes: an offer obligation (Angebotspflicht) is not a purchase obligation (Abnahmepflicht). See the fragility dossier.

## Disclosure states

`published | not_published | unknown` — see METHODOLOGY.md. `not_published` requires that the information was actively sought (media inquiry, official request, or our own check of operator publications).

## Canton regulation levels

| Value | Meaning |
|---|---|
| `dc_specific` | Rules that go beyond MuKEn and materially affect DCs (e.g. ZH waste heat offer duty) |
| `muken_standard` | MuKEn-based waste heat/efficiency provisions, nothing DC-specific (verified) |
| `in_revision` | Energy legislation currently under revision |
| `unverified` | Not yet checked against cantonal law (honest default for `base` tier) |

## Terms

| EN | DE | Note |
|---|---|---|
| Waste heat | Abwärme | Legally an air pollutant under USG Art. 7 |
| District heating network | Fernwärmenetz / Wärmeverbund | |
| Offer obligation | Angebotspflicht / Abgabepflicht | Duty to offer heat to third parties |
| Connection obligation | Anschlusspflicht | Duty of third parties to connect; largely absent in CH law |
| Large consumer | Grossverbraucher | > 0.5 GWh/a electricity (cantonal energy acts) |
| PUE | PUE (Power Usage Effectiveness) | Total energy / IT energy; excludes IT-internal efficiency |
| ERF | ERF (Energy Reuse Factor) | Share of energy reused outside the DC |
| Free cooling | Freecooling | Cooling without mechanical chillers |
| Direct-on-chip cooling | Direktkühlung am Chip | Liquid cooling at the processor |
| Server heater | Serverheizung | Compute placed at the heat consumer (60–65 °C) |
