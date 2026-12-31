"""Check the fork's manuscript inventory and documented local CI commands."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_numbered_chapters_match_the_manuscript_index(self):
        directory = ROOT / "docs" / "manuscript"
        index = (directory / "README.md").read_text(encoding="utf-8")
        chapters = re.findall(r"\((\d{2}_[^)]+\.md)\)", index)
        self.assertTrue(chapters)
        config = (directory / "config.yaml").read_text(encoding="utf-8")
        files = config.partition("files:")[2]
        configured = re.findall(
            r"""^ +-[ \t]+["']?(\d{2}_[\w-]+\.md)["']? *$""", files, re.M
        )
        self.assertEqual(configured, chapters)
        self.assertCountEqual(
            [path.name for path in directory.glob("[0-9][0-9]_*.md")], chapters
        )
        self.assertEqual(len({name[:2] for name in chapters}), len(chapters))

    def test_ci_guide_links_the_workflows_and_their_commands(self):
        guide = (ROOT / "docs" / "ci.md").read_text(encoding="utf-8")
        for name in ("archive-contract.yaml", "manuscript-validation.yml"):
            with self.subTest(workflow=name):
                path = Path(".github") / "workflows" / name
                self.assertIn(f"(../{path.as_posix()})", guide)
                workflow = (ROOT / path).read_text(encoding="utf-8")
                commands = re.findall(r"^ +run: (python .+)$", workflow, re.MULTILINE)
                self.assertTrue(commands)
                for command in commands:
                    self.assertIn(command, guide.splitlines())

    def test_cache_job_owner_guard_is_documented(self):
        workflow = Path(".github/workflows/cache-hubval-deps.yaml")
        source = (ROOT / workflow).read_text(encoding="utf-8")
        guard = re.search(r"github\.repository_owner == '[^']+'", source)
        self.assertIsNotNone(guard)
        guide = (ROOT / "docs" / "ci.md").read_text(encoding="utf-8")
        paragraphs = [
            paragraph for paragraph in guide.split("\n\n")
            if f"(../{workflow.as_posix()})" in paragraph
        ]
        self.assertEqual(len(paragraphs), 1)
        self.assertIn(guard.group(), paragraphs[0])
        self.assertIn("skipped on this fork", " ".join(paragraphs[0].split()))
