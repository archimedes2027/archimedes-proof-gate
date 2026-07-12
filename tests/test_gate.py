import json
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from archimedes_gate import (
    load_json,
    decide,
    create_receipt
)


ROOT = Path(__file__).resolve().parents[1]


class ArchimedesGateTests(unittest.TestCase):

    def setUp(self):
        self.policy = load_json(
            ROOT / "examples/policy.json"
        )

    def test_admit(self):
        packet = load_json(
            ROOT / "examples/allowed_action.json"
        )

        result = decide(
            self.policy,
            packet
        )

        self.assertEqual(
            result["decision"],
            "ADMIT"
        )

    def test_refuse(self):
        packet = load_json(
            ROOT / "examples/refuse_action.json"
        )

        result = decide(
            self.policy,
            packet
        )

        self.assertEqual(
            result["decision"],
            "REFUSE"
        )

    def test_escalate(self):
        packet = load_json(
            ROOT / "examples/escalate_action.json"
        )

        result = decide(
            self.policy,
            packet
        )

        self.assertEqual(
            result["decision"],
            "ESCALATE"
        )

    def test_receipt_no_execution(self):
        packet = load_json(
            ROOT / "examples/allowed_action.json"
        )

        result = decide(
            self.policy,
            packet
        )

        receipt = create_receipt(
            self.policy,
            packet,
            result
        )

        self.assertFalse(
            receipt["execution_performed"]
        )


if __name__ == "__main__":
    unittest.main()
