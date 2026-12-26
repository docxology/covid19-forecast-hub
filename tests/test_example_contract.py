"""Bind docs/example.md and data/forecast-audit.json to the repository bytes."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import unittest
from collections import defaultdict
from csv import DictReader
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def snapshot_commit() -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()


def git_show(source: str) -> bytes:
    return subprocess.check_output(["git", "show", source], cwd=ROOT)


class ExampleDocumentTests(unittest.TestCase):
    def test_documented_snippet_runs_cleanly_from_repo_root(self):
        text = (ROOT / "docs" / "example.md").read_text(encoding="utf-8")
        match = re.search(r"python3 - <<'PYTHON'\n(.*?)\nPYTHON", text, re.S)
        self.assertIsNotNone(match, "docs/example.md python block not found")
        result = subprocess.run(
            [sys.executable, "-c", match.group(1)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.strip().splitlines()), 2)


class AuditFactsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads((ROOT / "data" / "forecast-audit.json").read_text(encoding="utf-8"))
        cls.rows = list(DictReader(git_show(f"{cls.audit['source_revision']}:{cls.audit['source_path']}").decode("utf-8").splitlines()))

    def test_source_revision_is_on_history(self):
        rev = self.audit["source_revision"]
        result = subprocess.run(
            ["git", "merge-base", "--is-ancestor", rev, "HEAD"], cwd=ROOT
        )
        self.assertEqual(result.returncode, 0, f"{rev} is not reachable from HEAD")

    def test_source_bytes_match_recorded_sha256(self):
        source = f"{self.audit['source_revision']}:{self.audit['source_path']}"
        blob = subprocess.check_output(["git", "show", source], cwd=ROOT)
        self.assertEqual(hashlib.sha256(blob).hexdigest(), self.audit["sha256"])

    def test_recorded_audit_counts_and_medians_match_data(self):
        self.assertEqual(len(self.rows), self.audit["rows_checked"])
        self.assertEqual(len({r["location"] for r in self.rows}), self.audit["location_identifiers"])
        selected = defaultdict(list)
        for row in self.rows:
            if row["location"] == self.audit["sample_location"] and int(row["horizon"]) == self.audit["sample_horizon_weeks"]:
                selected[row["target"]].append((Decimal(row["output_type_id"]), Decimal(row["value"])))
        median = Decimal(str(self.audit["sample_quantile"]))
        medians = {
            "wk inc covid hosp": Decimal(str(self.audit["hospital_admissions_median"])),
            "wk inc covid prop ed visits": Decimal(str(self.audit["emergency_department_visit_proportion_median"])),
        }
        self.assertEqual(set(selected), set(medians))
        for target, points in selected.items():
            self.assertEqual(len(points), self.audit["quantiles_per_selected_target"])
            self.assertEqual(dict(points)[median], medians[target])


if __name__ == "__main__":
    unittest.main()
