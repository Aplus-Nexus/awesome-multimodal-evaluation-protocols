"""Offline metadata comparison; never runs an evaluator or asserts score validity."""
from __future__ import annotations
import argparse
import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE_FIELDS = (
    'benchmark', 'edition', 'dataset_revision', 'sample_set', 'metric', 'unit',
    'aggregation', 'modality', 'sampling', 'prompt', 'evaluator_revision',
    'parser', 'generation', 'backend', 'missing_policy',
)
EXTRA = {'mmmu': ('question_type_coverage',), 'mme': ('pairing',), 'video-mme': ()}
ALL_FIELDS = set(BASE_FIELDS) | {'record_id', 'model_revision', 'question_type_coverage', 'pairing'}

def load(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))

def validate_record(record):
    if not isinstance(record, dict):
        raise ValueError('record must be an object')
    if not isinstance(record.get('benchmark'), str) or record['benchmark'] not in EXTRA:
        raise ValueError('benchmark must name a catalog family')
    required = {'record_id', 'model_revision', *BASE_FIELDS, *EXTRA[record['benchmark']]}
    if required - record.keys():
        raise ValueError('missing required keys: ' + ', '.join(sorted(required-record.keys())))
    if record.keys() - ALL_FIELDS:
        raise ValueError('unrecognized keys: ' + ', '.join(sorted(record.keys()-ALL_FIELDS)))
    for k, v in record.items():
        if v is not None and (not isinstance(v, str) or not v.strip()):
            raise ValueError(f'{k}: expected a non-empty string or null')
    if not record['record_id']:
        raise ValueError('record_id cannot be unknown')
    if record['unit'] not in ('percent', 'fraction', 'points', None):
        raise ValueError('unit not recognized')
    return record

def compare(left, right):
    left, right = validate_record(left), validate_record(right)
    fields = list(BASE_FIELDS)
    fields += sorted(set(EXTRA[left['benchmark']]) | set(EXTRA[right['benchmark']]))
    mismatches, unknown = [], []
    for k in fields + ['model_revision']:
        lv, rv = left.get(k), right.get(k)
        if lv is None or rv is None:
            unknown.append({'field': k, 'left': lv, 'right': rv})
        # Unlike protocol fields, different checkpoint identifiers are expected
        # when comparing two models. Both identifiers must still be present.
        elif k != 'model_revision' and lv != rv:
            mismatches.append({'field': k, 'left': lv, 'right': rv})
    status = 'not-protocol-matched' if mismatches else (
        'insufficient-metadata' if unknown else 'protocol-matched-as-recorded')
    return {
        'status': status, 'left': left['record_id'], 'right': right['record_id'],
        'different_protocol_fields': mismatches, 'unknown_fields': unknown,
        'different_models': left['model_revision'] != right['model_revision'],
        'note': ('Exact comparison of caller-supplied metadata only; semantic '
                 'equivalence, correctness, actual sample coverage, and reproducibility are unverified.')
    }

def validate_catalog(root=ROOT):
    idx = load(root/'cards/index.json')
    card_ids = idx['cards']
    if len(card_ids) != len(set(card_ids)) or set(card_ids) != set(EXTRA):
        raise ValueError('catalog missing or duplicate family IDs')
    datetime.date.fromisoformat(idx['checked_on'])
    count = 0
    for cid in card_ids:
        c = load(root/'cards'/f'{cid}.json')
        if c['id'] != cid or not (root/'cards'/f'{cid}.md').is_file():
            raise ValueError(f'{cid}: unmatched JSON and Markdown card')
        datetime.date.fromisoformat(c['verified_on'])
        ids = [s['id'] for s in c['canonical_sources']]
        if not ids or len(ids) != len(set(ids)):
            raise ValueError(f'{cid}: missing or duplicate source IDs')
        kinds = {s['id']: s['kind'] for s in c['canonical_sources']}
        if not any(k == 'official' for k in kinds.values()):
            raise ValueError(f'{cid}: no official source')
        for s in c['canonical_sources']:
            if s['kind'] not in ('official','implementation','issue') or not s['url'].startswith('https://') or not s['locator']:
                raise ValueError(f'{cid}: invalid source record')
        variants = [v['id'] for v in c['variants']]
        if not variants or len(variants) != len(set(variants)):
            raise ValueError(f'{cid}: missing or duplicate variant IDs')
        for item in c['variants'] + c['pitfalls']:
            if not item['sources'] or set(item['sources']) - kinds.keys():
                raise ValueError(f'{cid}: reference to non-existent source')
            if item.get('status') == 'reported' and not any(kinds[s] == 'issue' for s in item['sources']):
                raise ValueError(f'{cid}: reported claim needs an issue link')
            if item.get('status') == 'documented' and not any(kinds[s] != 'issue' for s in item['sources']):
                raise ValueError(f'{cid}: documented claim needs non-issue source')
        if set(c['trace_fields']) != (set(BASE_FIELDS)-{'benchmark','edition'}) | set(EXTRA[cid]):
            raise ValueError(f'{cid}: run metadata fields do not align')
        count += len(variants)
    for path in sorted((root/'examples').glob('*.json')):
        validate_record(load(path))
    return {'families': len(card_ids), 'variants': count, 'status': 'passed'}

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('validate', help='validate references and input records offline')
    cmp = sub.add_parser('compare', help='match two record protocol conditions')
    cmp.add_argument('left',type=Path)
    cmp.add_argument('right',type=Path)
    args = ap.parse_args(argv)
    try:
        result = validate_catalog() if args.cmd == 'validate' else compare(load(args.left), load(args.right))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f'Invalid metadata: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    # Valid comparison always exits zero; inspect status for the scientific gate.
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
