import copy,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from catalog import load,selected,validate
class ManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.m=load()
    def test_valid(self): self.assertEqual(validate(self.m),[])
    def test_unique_ids(self):
        ids=[e["id"] for e in self.m["entries"]]; self.assertEqual(len(ids),len(set(ids)))
    def test_duplicate_rejected(self):
        b=copy.deepcopy(self.m); b["entries"].append(copy.deepcopy(b["entries"][0]))
        self.assertTrue(any("duplicate" in e for e in validate(b)))
    def test_profile_tiers_match(self):
        for e in self.m["entries"]: self.assertEqual(set(e["profile_tiers"]),set(e["profiles"]))
    def test_no_watchlist_default(self):
        for e in self.m["entries"]:
            if e["tier"]=="watchlist": self.assertNotIn("default",e["profile_tiers"].values())
    def test_lean_defaults(self):
        for p in self.m["profiles"]:
            d=[e for e in selected(self.m,p) if e["profile_tiers"].get(p)=="default"]
            self.assertLessEqual(len(d),5,p)
if __name__=="__main__": unittest.main()
