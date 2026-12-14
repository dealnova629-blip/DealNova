import json, pathlib, datetime, math, os, urllib.parse, urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1]
CHECKS=['tax','exchange','privacy','trademark','employment','affiliate_terms','commercial_host','image_rights','target_market']
def read(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
def now(): return datetime.datetime.now(datetime.timezone.utc)
def date(s):
    d=datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
    if d.tzinfo is None: raise ValueError('timezone required')
    return d

def normalize(rows,cfg,demo,at):
    out=[]; seen=set(); rejected=0
    for x in rows[:1000]:
        try:
            title=str(x['title']).strip()[:160]; category=str(x['category']).strip()[:60]; price=float(x['price'])
            if not title or not category or not math.isfinite(price) or price<=0: raise ValueError()
            item=dict(title=title,category=category,price=price,merchant=str(x.get('merchant','Exemple fictif'))[:80],currency=cfg['currency'])
            if not demo:
                u=urllib.parse.urlparse(x['url']); expiry=date(x['expires_at']); checked=date(x['checked_at'])
                if u.scheme!='https' or u.hostname not in cfg['allowed_hosts'] or u.username or u.password or expiry<=at or not at-datetime.timedelta(hours=24)<=checked<=at or x['currency']!=cfg['currency'] or not x.get('merchant'): raise ValueError()
                item.update(url=x['url'],expires_at=x['expires_at'],checked_at=x['checked_at'])
            key=(title.casefold(),item['merchant'].casefold(),price)
            if key in seen: raise ValueError()
            seen.add(key);out.append(item)
        except (ValueError,TypeError,KeyError,AttributeError,OverflowError): rejected+=1
    return out,rejected

def build():
    cfg=read('config/settings.json'); demo=cfg['mode']=='demo'; at=now()
    if demo: rows=read('config/demo.json')
    else:
        # GitHub Pages is reserved for the demo. Live output requires a separate authorized deployment.
        if os.getenv('GITHUB_ACTIONS')=='true' or cfg['mode']!='live' or os.getenv('DEALNOVA_APPROVED')!='yes' or not all(cfg.get('checks',{}).get(k) is True for k in CHECKS): raise ValueError('Commercial mode blocked')
        # Only operator-provided, authorized local exports; no scraping or unverified remote requests.
        from partners import collect
        items,report=collect(os.environ['DEALNOVA_FEED_DIR'],cfg,at)
        print(json.dumps(report))
        if not items: raise ValueError('No approved fresh offers')
        rows=items
        cfg['allowed_hosts']=sorted({h for p in cfg['partners'].values() for h in p.get('allowed_hosts',[])})
    if not isinstance(rows,list): raise ValueError('Expected JSON array')
    items,rejected=normalize(rows,cfg,demo,at)
    data=dict(demo=demo,currency=cfg['currency'],updated=at.isoformat(),items=items,rejected=rejected)
    dest=ROOT/'site/offers.json'; tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(dest)
    print(f'{len(items)} offers; {rejected} rejected; demo={demo}')
if __name__=='__main__': build()
