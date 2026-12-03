import sys, pathlib, unittest
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import build_mis

class MisTest(unittest.TestCase):
    def test_build(self):
        rows = {r["department"]: r for r in build_mis.build(root / "data")}
        self.assertEqual(rows["Sales"]["conversion_pct"], 15.0)
        self.assertEqual(rows["Operations"]["outstanding"], 150000)
        self.assertEqual(rows["Support"]["conversion_pct"], 0.0)

if __name__ == "__main__":
    unittest.main()
