import json, os, pathlib, urllib.request, urllib.parse, math, datetime
ROOT=pathlib.Path(__file__).resolve().parents[1]
def build():
    cfg=json.loads((ROOT/'config/settings.json').read_text())
    demo=cfg['mode']=='demo'
    if demo:
        rows=json.loads((ROOT/'config/demo.json').read_text())
    else:
        if cfg['mode']!='live' or not cfg['compliance_approved'] or os.getenv('DEALNOVA_APPROVED')!='yes':
            raise ValueError('Activation commerciale non autorisée')
        url=os.environ.get('DEALNOVA_FEED_URL') or cfg['feed_url']
        if urllib.parse.urlparse(url).scheme!='https': raise ValueError('Flux HTTPS requis')
        with urllib.request.urlopen(url,timeout=30) as r:
            if urllib.parse.urlparse(r.geturl()).scheme!='https': raise ValueError('Redirection non HTTPS')
            raw=r.read(2_000_001)
        if len(raw)>2_000_000: raise ValueError('Flux trop volumineux')
        rows=json.loads(raw)
    result=[]
    for x in rows[:1000]:
        price=float(x['price']); old=float(x.get('old_price',price))
        if not math.isfinite(price) or not math.isfinite(old) or price<0 or old<0: continue
        item=dict(title=str(x['title'])[:160],category=str(x['category'])[:60],price=price,old_price=old)
        if not demo:
            u=urllib.parse.urlparse(x['url'])
            if u.scheme!='https' or u.hostname not in cfg['allowed_hosts'] or u.username or u.password: continue
            expiry=datetime.datetime.fromisoformat(x['expires_at'].replace('Z','+00:00'))
            if expiry<=datetime.datetime.now(datetime.timezone.utc): continue
            item.update(url=x['url'],expires_at=x['expires_at'])
        result.append(item)
    data=dict(demo=demo,currency=cfg['currency'],updated=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=result)
    (ROOT/'site/offers.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__': build()
