import unittest,sys,pathlib,datetime,json,subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from build import normalize,now
class Tests(unittest.TestCase):
 def test_demo(self):
  subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True);d=json.loads((ROOT/'site/offers.json').read_text());self.assertTrue(d['demo']);self.assertEqual(len(d['items']),12);self.assertTrue(all('url' not in x for x in d['items']))
 def test_invalid(self):
  a=dict(title='A',category='Maison',price=5);items,n=normalize([a,a,dict(a,price=-1),dict(a,price='nan'),{}],{'currency':'MAD'},True,now());self.assertEqual((len(items),n),(1,4))
 def test_live(self):
  t=now();a=dict(title='A',category='Maison',price=5,merchant='Shop',currency='MAD',url='https://example.com/a',checked_at=t.isoformat(),expires_at=(t+datetime.timedelta(hours=1)).isoformat());items,n=normalize([a,dict(a,url='https://evil.test'),dict(a,expires_at=t.isoformat())],{'currency':'MAD','allowed_hosts':['example.com']},False,t);self.assertEqual((len(items),n),(1,2))
