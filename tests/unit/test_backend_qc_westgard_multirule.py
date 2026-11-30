"""Unit tests verifying module loading and exported symbols for backend/qc/westgard_multirule.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "qc", "westgard_multirule.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["QcControlSample", "WestgardEvaluation", "WestgardMultiruleEvaluator", "QualityControlLotProfile_001", "QualityControlLotProfile_002", "QualityControlLotProfile_003", "QualityControlLotProfile_004", "QualityControlLotProfile_005", "QualityControlLotProfile_006", "QualityControlLotProfile_007"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
