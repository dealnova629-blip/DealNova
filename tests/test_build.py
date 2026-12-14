import unittest,json,subprocess,sys,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
class BuildTest(unittest.TestCase):
    def test_demo(self):
        if json.loads((ROOT/'config/settings.json').read_text())['mode']!='demo': self.skipTest('live mode')
        subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True)
        d=json.loads((ROOT/'site/offers.json').read_text())
        self.assertTrue(d['demo']);self.assertGreater(len(d['items']),0);self.assertTrue(all('url' not in x for x in d['items']))
