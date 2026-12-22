# -*- coding: utf-8 -*-
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "ledger", "axioms_sample.csv")
TOOLS = os.path.join(ROOT, "tools")


def run(args):
    return subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=ROOT)


class TestDebtDashboard(unittest.TestCase):
    def test_ledger_loads_and_has_neg_controls(self):
        sys.path.insert(0, TOOLS)
        from debt_dashboard import load_ledger, summarize
        rows = load_ledger(LEDGER)
        self.assertGreaterEqual(len(rows), 20)
        s = summarize(rows)
        self.assertGreaterEqual(len(s["vacuous"]), 1, "负对照必须在场")
        self.assertGreaterEqual(len(s["placeholder"]), 1)

    def test_dashboard_renders(self):
        with tempfile.TemporaryDirectory() as td:
            out = os.path.join(td, "D.md")
            r = run([os.path.join(TOOLS, "debt_dashboard.py"),
                     "--ledger", LEDGER, "--out", out])
            self.assertEqual(r.returncode, 0, r.stderr)
            text = open(out, encoding="utf-8").read()
            self.assertIn("C-002", text)
            self.assertIn("真实证明率", text)

    def test_sweep_c002_supported_on_sample(self):
        r = run([os.path.join(TOOLS, "sweep_candidates.py"), "--ledger", LEDGER, "--json"])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        import json
        d = json.loads(r.stdout)
        self.assertEqual(d["verdict_sample_level"], "SUPPORTED")
        self.assertGreaterEqual(d["candidate_count"], 5)
        self.assertGreaterEqual(len(d["vacuous_refuted"]), 1, "虚假定理负对照须被识别")
        self.assertNotIn("A-026", d["candidates"])
        self.assertNotIn("A-027", d["candidates"])

    def test_empty_ledger_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            empty = os.path.join(td, "e.csv")
            open(empty, "w", encoding="utf-8").write("id,name\n")
            r = run([os.path.join(TOOLS, "debt_dashboard.py"),
                     "--ledger", empty, "--out", os.path.join(td, "o.md")])
            self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
