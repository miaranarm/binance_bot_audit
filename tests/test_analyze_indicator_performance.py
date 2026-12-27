import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
import analyze_indicator_performance as analysis  # noqa: E402


class InsufficientHistoryTests(unittest.TestCase):
    def test_writes_explicit_insufficient_outputs_without_failing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            old_ind, old_reg = analysis.OUT_IND, analysis.OUT_REG
            try:
                analysis.OUT_IND = root / "indicator_performance.csv"
                analysis.OUT_REG = root / "regime_performance.csv"
                analysis.write_insufficient_outputs("test: historique trop court")

                result = pd.read_csv(analysis.OUT_IND)
                self.assertEqual(len(result), len(analysis.FEATURES) * len(analysis.TARGETS))
                self.assertEqual(set(result["signal"]), {"INSUFFICIENT"})
                self.assertEqual(set(result["source"]), {"INSUFFICIENT_HISTORY"})
                self.assertTrue((result["nSlices"] == 0).all())
                self.assertTrue(analysis.OUT_REG.exists())
            finally:
                analysis.OUT_IND, analysis.OUT_REG = old_ind, old_reg


if __name__ == "__main__":
    unittest.main()
