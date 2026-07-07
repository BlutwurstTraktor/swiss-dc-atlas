#!/usr/bin/env python3
"""List data entries whose last_reviewed is older than the threshold (default 9 months)."""
import sys, glob, datetime
import yaml

THRESHOLD_DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 274
cutoff = datetime.date.today() - datetime.timedelta(days=THRESHOLD_DAYS)
stale = []
for path in glob.glob('data/**/*.yaml', recursive=True):
    if path.endswith('references.yaml') or '/stakeholders/' in path:
        continue
    with open(path) as f:
        doc = yaml.safe_load(f)
    lr = doc.get('last_reviewed')
    if lr is None:
        stale.append((path, 'missing'))
        continue
    if isinstance(lr, str):
        lr = datetime.date.fromisoformat(lr)
    if lr < cutoff:
        stale.append((path, str(lr)))
if stale:
    print(f'{len(stale)} entries older than {THRESHOLD_DAYS} days (cutoff {cutoff}):')
    for path, lr in sorted(stale):
        print(f'  {lr:12} {path}')
    sys.exit(1)
print('All entries fresh.')
