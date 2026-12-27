"""Run: python -m unittest test_reqtrace -v (from this folder)."""
import contextlib
import csv
import io
import os
import tempfile
import unittest

import reqtrace as trace

BASE = {"id": "REQ-ABC-001", "level": "high", "text": "The tool shall stop on gaps.",
        "verification": "test", "source": "example"}


class TraceTest(unittest.TestCase):
    def run_tool(self, reqs, code="", extra=()):
        with tempfile.TemporaryDirectory() as root:
            with open(os.path.join(root, "req.yaml"), "w", encoding="utf-8") as f:
                f.write(reqs if isinstance(reqs, str) else trace.yaml.safe_dump(reqs))
            with open(os.path.join(root, "sample.py"), "w", encoding="utf-8") as f:
                f.write(code)
            out = io.StringIO()
            args = ["--root", root, "--req", "req.yaml"] + [a.replace("ROOT", root) for a in extra]
            with contextlib.redirect_stdout(out):
                rc = trace.main(args)
            rows = None
            if extra:
                with open(os.path.join(root, "m.csv"), encoding="utf-8", newline="") as f:
                    rows = list(csv.reader(f))
            return rc, out.getvalue(), rows

    def test_linked_requirement_passes(self):
        self.assertEqual(self.run_tool([BASE], "# @test REQ-ABC-001\n")[0], 0)

    def test_missing_test_is_a_gap(self):
        rc, out, _ = self.run_tool([BASE], "# @req REQ-ABC-001\n")
        self.assertEqual(rc, 1)
        self.assertIn("no @test tag", out)

    def test_unknown_tag_is_a_gap(self):
        rc, out, _ = self.run_tool([BASE], "# @test REQ-ABC-001\n# @test REQ-ABC-999\n")
        self.assertEqual(rc, 1)
        self.assertIn("REQ-ABC-999", out)

    def test_analysis_needs_no_tag_but_is_reported(self):
        rc, out, _ = self.run_tool([dict(BASE, verification="analysis")])
        self.assertEqual(rc, 0)
        self.assertIn("1 need manual verification", out)

    def test_invalid_input(self):
        bad = [[BASE, BASE], [dict(BASE, level="x")], [dict(BASE, id="X-1")],
               [dict(BASE, extra="y")], [{"id": "REQ-ABC-001"}], [], "a: [", ["text"]]
        for reqs in bad:
            with self.subTest(reqs=reqs):
                self.assertEqual(self.run_tool(reqs)[0], 2)

    def test_missing_file(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(trace.main(["--root", "/nonexistent"]), 2)

    def test_csv_matrix(self):
        rc, _, rows = self.run_tool([BASE], "# @test REQ-ABC-001\n", ("--csv", "ROOT/m.csv"))
        self.assertEqual(rc, 0)
        self.assertEqual(rows[1], ["REQ-ABC-001", "high", "test", "", "sample.py:1"])


if __name__ == "__main__":
    unittest.main()
