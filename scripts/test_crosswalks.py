"""Run python3 -m unittest discover -s scripts -p test_crosswalks.py"""
import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from check_crosswalks import ATTRIBUTION, HEADER, check


class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.meta = dict(controlCount=1, frameworks=[dict(key="test", name="Sample")],
                         source="https://keelgrc.com/open-source/",
                         attribution=ATTRIBUTION, license="CC-BY-4.0")
        self.refs = ["001(a)", "01.2-B"]
        self.name = 'A, "quoted" title — sample'
        self.control = dict(key="example", name=self.name, crosswalks={"test": self.refs})
        self.rows = [["example", self.name, "test", "Sample", ref] for ref in reversed(self.refs)]

    def write(self, *, stale=False):
        doc = dict(meta=self.meta.copy(), controls=[self.control])
        raw = json.dumps(doc, ensure_ascii=False, indent=2) + "\n"
        doc["meta"]["version"] = "sha256-" + hashlib.sha256(raw.encode()).hexdigest()
        if stale:
            doc["controls"][0]["description"] = "Edited after hashing"
        (self.root / "crosswalks.json").write_text(json.dumps(doc), encoding="utf-8")
        with (self.root / "crosswalks.csv").open("w", newline="", encoding="utf-8") as stream:
            csv.writer(stream).writerows([HEADER, *self.rows])

    def reject(self, reason):
        self.write()
        with self.assertRaisesRegex(ValueError, reason):
            check(self.root)

    def test_reordered_rows_and_quoted_names(self):
        self.rows[0][-1] += " "
        self.write()
        self.assertEqual(check(self.root)[:3], (1, 1, 2))

    def test_equal_counts_different_clause(self):
        for ref in ("1(a)", "001a"):
            with self.subTest(ref=ref):
                self.rows[1][-1] = ref
                self.reject("missing 1.*Extra 1")

    def test_duplicate_in_both_files(self):
        self.refs.append(self.refs[0])
        self.rows.append(self.rows[1])
        self.reject("Duplicate JSON mapping")

    def test_duplicate_csv(self):
        self.rows.append(self.rows[0])
        self.reject("Duplicate CSV mapping")

    def test_unknown_control(self):
        self.rows[0][0] = "missing"
        self.reject("Unknown CSV key")

    def test_unknown_framework(self):
        self.control["crosswalks"]["unlisted"] = ["001"]
        self.reject("Unknown JSON framework")

    def test_unused_framework(self):
        self.meta["frameworks"].append(dict(key="unused", name="Unused"))
        self.reject("Unused frameworks")

    def test_wrong_control_count(self):
        self.meta["controlCount"] = 2
        self.reject("Control count mismatch")

    def test_stale_version(self):
        self.write(stale=True)
        with self.assertRaisesRegex(ValueError, "Version digest mismatch"):
            check(self.root)

    def test_changed_attribution(self):
        self.meta["attribution"] = ""
        self.reject("attribution")

    def test_changed_label(self):
        self.rows[0][3] = "Another name"
        self.reject("CSV name mismatch")

    def test_missing_row(self):
        self.rows.pop()
        self.reject("missing 1.*Extra 0")
