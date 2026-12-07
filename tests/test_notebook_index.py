import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/notebook_index.py"


class NotebookIndexTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.org")
        (self.root / "README.md").write_text("# Experiments\n")
        self.table = self.root / "notebook_metadata.csv"
        self.table.write_text(
            "filename,type,description,mod_time\n"
            "benchmark.ipynb,benchmark,baseline,2026-10-15\n"
            "26.10.15-quickstart sample (1).ipynb,quickstart,,2026-10-01\n"
        )
        (self.root / ".gitignore").write_text("ignored.ipynb\n")
        for name in ["26.10.15-quickstart sample (1).ipynb", "benchmark.ipynb", "ignored.ipynb"]:
            (self.root / name).write_text("{}\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Initial notebooks")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def index(self, *args, **env):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], cwd=self.root,
            env={**os.environ, **env}, capture_output=True, text=True,
        )

    def test_both_views_use_valid_links_and_dates(self):
        result = self.index()
        self.assertEqual(result.returncode, 0, result.stderr)
        text = (self.root / "README.md").read_text()
        self.assertEqual(text.count("26.10.15-quickstart%20sample%20%281%29.ipynb"), 2)
        self.assertIn("2026-10-15", text)
        views = text.split("</details>")
        self.assertLess(views[0].index("2026-10-15"), views[0].index("2026-10-01"))
        self.assertLess(views[1].index("### quickstart"), views[1].index("### benchmark"))
        self.assertIn("| quickstart |  | 2026-10-01 |", text)
        self.assertNotIn("ignored.ipynb", text)

    def test_hook_checks_pushed_revision_not_working_readme(self):
        result = self.index()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.git("add", "README.md")
        self.git("commit", "-qm", "Index")
        self.assertEqual(self.index("--check").returncode, 0)
        (self.root / "26.12.07-driver_gene new.ipynb").write_text("{}\n")
        self.git("add", "--", "26.12.07-driver_gene new.ipynb")
        self.git("commit", "-qm", "Add notebook without index")
        outdated = self.git("rev-parse", "HEAD")
        result = self.index()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing notebooks", result.stderr)
        self.table.write_text(self.table.read_text() + "26.12.07-driver_gene new.ipynb,unkown,example,2026-12-07\n")
        self.assertEqual(self.index().returncode, 0)
        self.assertEqual(self.index("--check", PRE_COMMIT_TO_REF=outdated).returncode, 1)
        self.git("add", "README.md", self.table.name)
        self.git("commit", "-qm", "Update index")
        self.assertEqual(self.index("--check").returncode, 0)
        self.assertEqual(self.index("--check", PRE_COMMIT_TO_REF=outdated).returncode, 1)

    def test_metadata_is_source_of_truth_for_both_views(self):
        table = self.table
        original = table.read_text()
        table.write_text(original.replace("benchmark,baseline", 'case,"A, B | C"'))
        result = self.index()
        self.assertEqual(result.returncode, 0, result.stderr)
        readme = self.root / "README.md"
        self.assertEqual(readme.read_text().count(r"A, B \| C"), 2)
        self.assertIn("### case（1）", readme.read_text())
        self.git("add", ".")
        self.git("commit", "-qm", "Record index")
        self.assertEqual(self.index("--check").returncode, 0)
        table.write_text(original)
        self.assertEqual(self.index("--check").returncode, 0)
        self.git("add", table.name)
        self.git("commit", "-qm", "Drop override without regenerating")
        self.assertEqual(self.index("--check").returncode, 1)
        self.assertEqual(self.index().returncode, 0)
        self.assertNotIn(r"A, B \| C", readme.read_text())
