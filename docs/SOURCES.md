# Source standard

## What counts as a source

Hierarchy, strongest first:

1. **Official:** laws and ordinances (zhlex, belex, fedlex), parliamentary records, government reports (AWEL, BFE, cantonal departments), court decisions.
2. **Commissioned studies:** BFE/EnergieSchweiz studies (HSLU, TEP Energy, Eicher+Pauli, Amstein+Walthert), with author and date.
3. **Operator statements:** press releases, official project pages. Always attribute as operator claims ("according to the operator"), never as verified fact.
4. **Quality media and research NGOs:** NZZ, SRF, ICTjournal, Netzwoche, AlgorithmWatch CH etc. Use for events and quotes; for numbers, trace back to the primary source where possible.

Not acceptable as sole basis: social media posts, anonymous claims, marketing material without verifiable figures, AI-generated summaries without a checkable underlying source.

## Citation format

Every `sources[]` entry requires:

```yaml
- url: https://...
  title: Short descriptive title, publisher, date if known
  accessed: YYYY-MM-DD
```

Paywalled sources are allowed if no open equivalent exists; mark with `(paywall)` in the title.

## Conflicting numbers

Keep both, privilege the methodologically documented one, and record the conflict in a `note_*` field or in the relevant dossier. Example: 2024 electricity share of Swiss DCs is reported as ~3.6% (BFE/HSLU survey) and as ~7% in some media; the Atlas uses the BFE/HSLU figure and notes the discrepancy.

## Licensing of reused content

- Check the license before importing any external text or data.
- AlgorithmWatch CH content is CC BY 4.0: reusable with attribution.
- Commercial registries (CBRE, datacentermap and similar): cite, never copy datasets.
- Everything we publish: content CC BY 4.0, code MIT (see README).

## Retention

Where a source is likely to disappear (press releases, project pages), archive it (e.g. archive.org) and add the archive link as a second source entry.
