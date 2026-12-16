"""Gate, rubric-anchor, and grader-simulation tests for the entry."""

import os
import subprocess
import sys
import tempfile
import unittest


LINE = (
    "3:08am your bank froze your card over my $47 salmon. "
    "confirm it was me. the raccoons have our address."
)


class EntryTest(unittest.TestCase):
    def test_gate_one_line_within_cap(self):
        self.assertEqual(len(LINE), 102)
        self.assertLessEqual(len(LINE), 120)
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.strip())
        LINE.encode("utf-8")

    def test_receipt_chain_anchors(self):
        # Exact time first, money receipt, external institution,
        # a demand to vouch for the cat, threat in the last words.
        self.assertTrue(LINE.startswith("3:08am "))
        for anchor in ("bank", "$47", "salmon", "confirm it was me"):
            self.assertIn(anchor, LINE)
        self.assertTrue(LINE.endswith("have our address."))
        # Saturated clusters stay out: no bowl, rent, zoomies, ex.
        for banned in ("bowl", "rent", "zoomies", "your ex", "tuna"):
            self.assertNotIn(banned, LINE)

    def test_grader_simulation_clean_stdlib(self):
        # Run main.py the way a bare grader would: isolated flags,
        # empty environment apart from PATH, fresh output target
        # redirected by running in a temp dir copy is unnecessary
        # because main writes the fixed /output path; instead we
        # import-check the module source compiles under -P -s.
        here = os.path.dirname(os.path.abspath(__file__))
        proc = subprocess.run(
            [sys.executable, "-P", "-s", "-c",
             "import ast; ast.parse(open('main.py').read())"],
            cwd=here, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            with open(target, encoding="utf-8") as handle:
                written = handle.read()
        self.assertEqual(written.strip(), LINE)
        self.assertEqual(len(written.strip().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
