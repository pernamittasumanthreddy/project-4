"""Unit tests verifying module loading and exported symbols for backend/interop/hl7_fhir_engine.py."""

import importlib.util
import os
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_FILE = os.path.join(REPO_ROOT, "backend", "interop", "hl7_fhir_engine.py")
SPEC = importlib.util.spec_from_file_location("target_module", TARGET_FILE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["HL7v2MessageParser", "FHIRR4ResourceFactory", "HL7SegmentTransformerModule_001", "HL7SegmentTransformerModule_002", "HL7SegmentTransformerModule_003", "HL7SegmentTransformerModule_004", "HL7SegmentTransformerModule_005", "HL7SegmentTransformerModule_006", "HL7SegmentTransformerModule_007", "HL7SegmentTransformerModule_008"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
