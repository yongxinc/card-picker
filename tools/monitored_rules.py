"""Append-only overlay. No network and no inference of bank terms."""
import hashlib
import json
import math
from copy import deepcopy
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
HOSTS = json.loads((HERE / 'monitor_config.json').read_text(encoding='utf-8'))


def digest(x):
    return hashlib.sha256(x.encode('utf-8')).hexdigest()


def fingerprint(rule):
    return digest(json.dumps(rule, ensure_ascii=False, sort_keys=True, separators=(',', ':')))


def load(path, key):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('version') != 1 or not isinstance(data.get(key), list):
        raise ValueError(f'invalid {path}: expected version 1, {key} list')
    return data[key]


def official(url, banks):
    try:
        u = urlsplit(url)
        return (u.scheme == 'https' and not u.username and not u.password
                and u.hostname in {h for b in banks for h in HOSTS.get(b, [])}
                and (u.port in (None, 443) or
                     (u.hostname == 'portal.tcb-bank.com.tw' and u.port == 8443)))
    except (ValueError, TypeError):
        return False


def day(x):
    if not isinstance(x, str) or len(x) != 10 or date.fromisoformat(x).isoformat() != x:
        raise ValueError(f'invalid date: {x!r}')
    return x


def active(r, d):
    return r.get('s', '0000-01-01') <= d <= r.get('e', '9999-12-31')


def scope(r):
    return (r['sl'], *(tuple(sorted(r.get(k, []))) for k in ('at','ex','pay','q','dow')),
            r.get('g'), r.get('even', 0))


def hexhash(x):
    return isinstance(x, str) and len(x) == 64 and all(c in '0123456789abcdef' for c in x)


def validate(r, places, questions):
    allowed = set('sl r at pay lab ex q e s cap per min n dow even g'.split())
    if not isinstance(r, dict) or set(r)-allowed or not set('sl r at pay lab s e'.split()) <= set(r):
        raise ValueError('invalid rule fields')
    if day(r['s']) > day(r['e']):
        raise ValueError('reversed date range')
    if not isinstance(r['sl'],str) or r['sl'] not in 'abcdi' or len(r['sl']) != 1 or not isinstance(r['lab'], str) or not r['lab']:
        raise ValueError('invalid slot or label')
    for k, known in [('at', places|{'*','sea'}), ('ex',places|{'*','sea'}),
                     ('pay',set('* card apay icash jko line phys pi pxpay tspay'.split())),
                     ('q',set(questions)), ('dow',set(range(7)))]:
        if k in r and (not isinstance(r[k], list) or not set(r[k]) <= known or
                       len(set(r[k])) != len(r[k]) or (k in ('at','pay') and not r[k])):
            raise ValueError(f'invalid {k}')
    for k in ('r','cap','min'):
        if k in r and (type(r[k]) not in (int,float) or not math.isfinite(r[k]) or r[k]<0):
            raise ValueError(f'invalid {k}')
    if r['r'] > 100 or ('cap' in r and r.get('per') not in ('月','週','季','期')):
        raise ValueError('invalid rate or cap period')
    if 'per' in r and (r['per'] not in ('月','週','季','期') or 'cap' not in r):
        raise ValueError('invalid cap period')
    if 'even' in r and r['even'] != 1 or 'g' in r and r['g'] not in ('m','s','t','v'):
        raise ValueError('invalid group/date flag')
    if 'n' in r and not isinstance(r['n'], str):
        raise ValueError('invalid note')


def apply_updates(cards, places, questions, entries, updated):
    """Return copies; any invalid entry aborts the entire build."""
    cards = deepcopy(cards)
    byid = {c['id']:c for c in cards}
    for u in entries:
        c = byid.get(u.get('card_id'))
        method = u.get('method')
        if not c or method not in ('human_reviewed','exact_renewal') or u.get('approved') is not True:
            raise ValueError('unknown card or unapproved update')
        if not official(u.get('source_url'), [c['b']]) or not hexhash(u.get('source_sha')):
            raise ValueError('invalid official source')
        if not isinstance(u.get('evidence'),str) or not u['evidence'].strip():
            raise ValueError('missing evidence')
        checked = day(u['verified_at'])
        old = next((r for r in c['rules'] if fingerprint(r)==u.get('old_rule_sha')),None)
        r = u['rule']
        validate(r, places, questions)
        if not old or not old.get('e') or r['s'] <= old['e'] or r['sl'] != old['sl']:
            raise ValueError('requires an existing finite rule and non-overlapping successor')
        if method == 'exact_renewal':
            if (not hexhash(u.get('masked_sha')) or not u.get('watch_id') or
                {k:v for k,v in old.items() if k not in ('s','e')} !=
                {k:v for k,v in r.items() if k not in ('s','e')}):
                raise ValueError('exact renewal cannot change terms')
        if r not in c['rules']:
            # Auto-renewal must not restore removed merchants when a new overlapping
            # campaign is already entered under a modified scope. Human review may
            # explicitly add a distinct scope, but equal scope is always rejected.
            def intersects(a,b):
                return '*' in a or '*' in b or bool(set(a)&set(b))
            if method=='exact_renewal' and any(
                x.get('s','0000-01-01')>old['e'] and x['s']<=r['e']
                and r['s']<=x.get('e','9999-12-31')
                and x['sl']==r['sl'] and intersects(x['at'],r['at'])
                and intersects(x['pay'],r['pay']) for x in c['rules']):
                raise ValueError('existing successor overlaps merchants or payment; manual review required')
            if any(scope(x)==scope(r) and x.get('s','0000-01-01')<=r['e']
                   and r['s']<=x.get('e','9999-12-31') for x in c['rules']):
                raise ValueError('overlapping applicability scope; manual review required')
            c['rules'].append(deepcopy(r))
        if not any(s[1]==u['source_url'] for s in c['src']):
            c['src'].append([c['b']+' 官方公告',u['source_url']])
        # Do not let an old card-wide warning falsely claim that no announcement
        # exists. Keep its original wording as a historical note, without treating
        # one appended rule as confirmation of every other benefit.
        prefix='部分優惠已有接續規則；其他優惠仍需確認。舊整理紀錄：'
        if c.get('af') and not c['af'].startswith(prefix):
            c['af']=prefix+c['af']
        updated = max(updated, checked)
    return cards, updated


def write_cards(path, places, questions, cards, updated):
    d=json.dumps
    Path(path).write_text('{"updated":'+d(updated)+',\n"places":[\n'+
        ',\n'.join(d(c,ensure_ascii=False) for c in places)+'],\n"questions":{\n'+
        ',\n'.join(d(k)+':'+d(v,ensure_ascii=False) for k,v in questions.items())+'},\n"cards":[\n'+
        ',\n'.join(d(c,ensure_ascii=False) for c in cards)+'\n]}\n', encoding='utf-8')
