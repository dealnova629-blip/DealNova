import unittest,tempfile,pathlib,json,sys,datetime
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from partners import collect
from build import now
class PartnerTests(unittest.TestCase):
 def test_blocked(self):
  with tempfile.TemporaryDirectory() as d:
   self.assertEqual(collect(d,{})[0],[])
 def test_feed(self):
  with tempfile.TemporaryDirectory() as d:
   t=now(); row=dict(title='Test',category='Maison',price=10,merchant='Test',currency='MAD',url='https://example.com/a',checked_at=t.isoformat(),expires_at=(t+datetime.timedelta(hours=1)).isoformat())
   pathlib.Path(d,'temu.json').write_text(json.dumps([row,dict(row,url='https://bad.test'),row]))
   cfg={'partners':{'temu':dict(approved=True,feed_rights=True,payment_verified=True,allowed_hosts=['example.com'])}}
   items,report=collect(d,cfg,t); self.assertEqual(len(items),1);self.assertEqual(report['temu']['rejected'],2)
