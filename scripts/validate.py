#!/usr/bin/env python3
"""Lightweight local validation before CI. Checks YAML parses, required keys, enum values, source presence."""
import glob, sys
import yaml

ERRORS = []
FAC_STATUS = {'operating','under_construction','planned','blocked','decommissioned'}
FAC_CAT = {'colo_global','colo_local','enterprise_large','enterprise_small'}
HEAT = {'none','offer_obligation','agreed','operating','unknown'}
DISCLOSURE = {'published','not_published','unknown'}
REG = {'dc_specific','muken_standard','in_revision','unverified'}
TIER = {'base','extended','dossier'}
CANTONS = {'ZH','BE','LU','UR','SZ','OW','NW','GL','ZG','FR','SO','BS','BL','SH','AR','AI','SG','GR','AG','TG','TI','VD','VS','NE','GE','JU'}

def err(path, msg):
    ERRORS.append(f'{path}: {msg}')

for path in glob.glob('data/facilities/*.yaml'):
    d = yaml.safe_load(open(path))
    for key in ('id','name','operator','category','status','canton','municipality','heat_reuse','sources','last_reviewed'):
        if key not in d: err(path, f'missing key {key}')
    if d.get('status') not in FAC_STATUS: err(path, f'bad status {d.get("status")}')
    if d.get('category') not in FAC_CAT: err(path, f'bad category {d.get("category")}')
    if d.get('canton') not in CANTONS: err(path, f'bad canton {d.get("canton")}')
    hr = d.get('heat_reuse') or {}
    if hr.get('status') not in HEAT: err(path, f'bad heat_reuse.status {hr.get("status")}')
    for f in ('power_sourcing','water_use','pue'):
        block = d.get(f)
        if block and block.get('disclosure') not in DISCLOSURE:
            err(path, f'bad {f}.disclosure {block.get("disclosure")}')
    if not d.get('sources'): err(path, 'at least one source required')
    for s in d.get('sources') or []:
        if not s.get('url') or not s.get('accessed'): err(path, 'source needs url and accessed')

for path in glob.glob('data/cantons/*.yaml'):
    d = yaml.safe_load(open(path))
    if d.get('id') not in CANTONS: err(path, f'bad canton id {d.get("id")}')
    if d.get('tier') not in TIER: err(path, f'bad tier {d.get("tier")}')
    if d.get('regulation_level') not in REG: err(path, f'bad regulation_level {d.get("regulation_level")}')
    if 'last_reviewed' not in d: err(path, 'missing last_reviewed')
    for r in d.get('rules') or []:
        if not r.get('source'): err(path, f'rule {r.get("ref")} needs a source')

for path in glob.glob('data/stakeholders/*.yaml'):
    d = yaml.safe_load(open(path))
    for key in ('id','name','type','role_de','role_en','url'):
        if key not in d: err(path, f'missing key {key}')

if ERRORS:
    print(f'{len(ERRORS)} problem(s):')
    for e in ERRORS: print(' ', e)
    sys.exit(1)
print('All data files valid.')
