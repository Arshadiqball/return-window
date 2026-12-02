import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "return-window" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "return-window" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_return_window", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'ordered': '2026-11-01', 'days': 30, 'today': '2026-12-02', 'reply': 'I can refund you today.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("return window" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
