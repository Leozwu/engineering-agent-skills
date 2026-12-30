import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = "empirical-research"
DESIGN = "design-two-pager"
ENGINEERING = "repo-engineering-workflow"


class Installation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="skill tests ")
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.dest = self.home / ".agents/skills"

    def run_installer(self, *args, success=True, root=ROOT):
        result = subprocess.run(
            ["bash", root / "scripts/install.sh", *args],
            env=dict(os.environ, HOME=str(self.home)), cwd=self.home,
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout + result.stderr

    def test_preview_no_writes(self):
        self.assertIn(RESEARCH, self.run_installer("--dry-run", "--backup"))
        self.assertFalse(self.dest.parent.exists())

    def test_repeat_install(self):
        self.run_installer()
        self.assertEqual({p.name for p in self.dest.iterdir()}, {RESEARCH, DESIGN, ENGINEERING})
        self.assertEqual(self.run_installer("--backup").count("Unchanged"), 3)
        self.assertFalse(list(self.dest.parent.glob("engineering-skills-backup-*")))

    def test_select_one(self):
        dest = self.home / "alternate skills"
        self.run_installer("--dest", dest, RESEARCH)
        self.assertEqual(list(dest.iterdir()), [dest / RESEARCH])
        for path in ("SKILL.md", "agents/openai.yaml"):
            self.assertEqual((dest / RESEARCH / path).read_bytes(),
                             (ROOT / "skills" / RESEARCH / path).read_bytes())

    def test_standalone_skills_keep_upstream_notices(self):
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes()
        for name in (RESEARCH, DESIGN):
            with self.subTest(skill=name):
                self.run_installer(name)
                self.assertEqual((self.dest / name / "THIRD_PARTY_NOTICES.md").read_bytes(),
                                 notices)

    def test_conflict_and_backup(self):
        for name in (DESIGN, ENGINEERING):
            (self.dest / name).mkdir(parents=True)
            (self.dest / name / "SKILL.md").write_text("my local edits")
        self.run_installer(success=False)
        self.assertFalse((self.dest / RESEARCH).exists())
        self.run_installer("--backup", "--dry-run")
        self.assertEqual((self.dest / DESIGN / "SKILL.md").read_text(), "my local edits")
        self.run_installer("--backup")
        saved, = self.dest.parent.glob("engineering-skills-backup-*")
        for name in (DESIGN, ENGINEERING):
            self.assertEqual((saved / name / "SKILL.md").read_text(), "my local edits")
            self.assertTrue((self.dest / name / "agents/openai.yaml").is_file())

    def test_protect_symlinks_and_files(self):
        self.dest.mkdir(parents=True)
        (self.dest / DESIGN).symlink_to(self.home / "absent")
        (self.dest / ENGINEERING).write_text("local")
        output = self.run_installer("--backup", success=False)
        self.assertIn(DESIGN, output)
        self.assertIn(ENGINEERING, output)
        self.assertFalse((self.dest / RESEARCH).exists())

    def test_bad_name_or_self_install(self):
        self.run_installer("../outside", success=False)
        self.run_installer("--dest", ROOT / "skills", "--backup", success=False)
        self.assertFalse(self.dest.exists())

    def test_invalid_copy(self):
        copy = self.home / "copy"
        for folder in ("scripts", "skills"):
            shutil.copytree(ROOT / folder, copy / folder)
        (copy / "skills" / ENGINEERING / "SKILL.md").write_text("missing metadata")
        self.assertIn("description", self.run_installer(root=copy, success=False))
        self.assertFalse(self.dest.exists())


if __name__ == "__main__":
    unittest.main()
