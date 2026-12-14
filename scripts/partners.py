"""Authorized normalized local exports only; no scraping or network calls."""
import json, pathlib, datetime
from build import normalize, now, CHECKS
PARTNERS=('temu','jumia','aliexpress','amazon','admitad','awin')
def collect(folder, config, at=None):
    at=at or now(); result=[]; report={}
    for name in PARTNERS:
        p=config.get('partners',{}).get(name,{})
        if not all(p.get(k) is True for k in ('approved','feed_rights','payment_verified')) or not p.get('allowed_hosts'):
            report[name]='blocked'; continue
        path=pathlib.Path(folder)/(name+'.json')
        if not path.is_file(): report[name]='missing'; continue
        try:
            if path.stat().st_size>5_000_000: raise ValueError('size')
            rows=json.loads(path.read_text(encoding='utf-8'))
            if not isinstance(rows,list): raise ValueError('format')
            items,rejected=normalize(rows,{'currency':'MAD','allowed_hosts':p['allowed_hosts']},False,at)
            for item in items: item['partner']=name
            result.extend(items); report[name]={'accepted':len(items),'rejected':rejected}
        except (ValueError,OSError,TypeError): report[name]='invalid'
    unique={}
    for item in result:
        key=(item['merchant'].casefold(),item['title'].casefold(),item['price'])
        unique.setdefault(key,item)
    return list(unique.values()),report
