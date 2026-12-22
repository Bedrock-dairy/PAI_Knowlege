import importlib.machinery
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import vault  # noqa: E402

loader = importlib.machinery.SourceFileLoader("pai", str(REPO / "pai"))
pai = importlib.util.module_from_spec(importlib.util.spec_from_loader("pai", loader))
loader.exec_module(pai)


class VaultTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.vault = self.root / "private"
        paths = {k: self.root / k for k in ("private", "knowledge", "projects", "repo")}
        pai.make_vault("private", self.vault, paths, history=True)
        pai.make_vault("knowledge-base", self.root / "knowledge", paths, history=False)

    def run_vault(self, *args, ok=True, where=None):
        done = subprocess.run([sys.executable, REPO / "tools" / "vault.py", "--vault", where or self.vault, *args],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode == 0, ok, done.stdout + done.stderr)
        return done.stdout + done.stderr

    def write(self, name, text):
        path = self.vault / name
        path.write_text(text, encoding="utf-8")
        return name

    def test_questions_match_the_pages(self):
        asked = vault.questions()
        self.assertEqual(list(asked), list(range(1, 17)))
        for q in asked.values():
            for name in q["files"]:
                self.assertTrue((self.vault / name).is_file(), name)
        used = {name for q in asked.values() for name in q["files"]}
        self.assertEqual(len(used), 12)

    def test_new_vaults_are_clean(self):
        self.assertEqual(vault.lint(self.vault), [])
        self.assertEqual(vault.lint(self.root / "knowledge"), [])
        self.assertNotIn("{", (self.vault / "AGENTS.md").read_text(encoding="utf-8"))

    def test_intake_keeps_its_place(self):
        self.assertIn("QUESTION 1 of 16", self.run_vault("intake", "next"))
        for n in range(1, 16):
            self.write("Inbox/answer.md", f"Antwoord {n} é")
            self.assertIn(f"QUESTION {n + 1} of 16", self.run_vault("intake", "save", str(n), "Inbox/answer.md"))
        self.assertFalse((self.vault / "Inbox/answer.md").exists())
        self.assertIn("INTAKE COMPLETE", self.run_vault("intake", "skip", "16"))
        shown = self.run_vault("intake", "show")
        self.assertIn("Antwoord 15 é", shown)
        self.assertIn("(no answer)", shown)

    def test_intake_refuses_bad_input(self):
        self.write("Inbox/answer.md", "  ")
        self.run_vault("intake", "save", "1", "Inbox/answer.md", ok=False)
        self.run_vault("intake", "save", "17", "Inbox/answer.md", ok=False)
        self.run_vault("intake", "save", "1", ok=False)
        self.run_vault("intake", "next", ok=False, where=self.root / "knowledge")

    def test_sources_and_tidy_up(self):
        for n in range(5):
            self.write("Inbox/source.md", f"Text {n}")
            self.run_vault("source", 'Same: "title"', "Inbox/source.md", "--url", "https://example.com")
        self.assertEqual(len(list((self.vault / "Sources").glob("*.md"))), 5)
        self.write("Inbox/source.md", "Text 0")
        self.assertIn("Already saved", self.run_vault("source", "Other", "Inbox/source.md"))
        self.assertIn("TIDY-UP DUE: 5", self.run_vault("save", "x"))
        self.assertNotIn("TIDY-UP DUE", self.run_vault("save", "--kind", "lint", "y"))

    def test_source_outside_inbox_is_kept(self):
        outside = self.root / "report.md"
        outside.write_text("Report", encoding="utf-8")
        self.run_vault("source", "Report", str(outside))
        self.assertTrue(outside.exists())

    def test_lint_finds_problems(self):
        self.write("Wiki/alone.md", "No header, links to [[nowhere]] but not `[[code]]`")
        out = self.run_vault("lint", ok=False)
        for text in ("[[nowhere]]", "not in Wiki/index.md", "no other page links", "needs a type", "fewer than 2"):
            self.assertIn(text, out)
        self.assertNotIn("[[code]]", out)

    def test_linked_wiki_passes(self):
        self.write("Inbox/source.md", "Text")
        out = self.run_vault("source", "Milk prices", "Inbox/source.md")
        self.assertIn("Wiki/source-milk-prices.md", out)
        self.assertIn("no page uses this source", self.run_vault("lint", ok=False))
        name = next((self.vault / "Sources").glob("*.md")).name
        self.write("Wiki/source-milk-prices.md",
                   f"---\ntype: source\nsources: [Sources/{name}]\n---\n[[dairy]] [[overview|big picture]]")
        self.write("Wiki/dairy.md", "---\ntype: concept\n---\n[[source-milk-prices]] [[overview]]")
        self.write("Wiki/index.md", "[[dairy]] [[source-milk-prices]]")
        self.assertIn("No problems.", self.run_vault("lint"))

    def test_core_questions_come_first(self):
        for n in range(1, 8):
            out = self.run_vault("intake", "skip", str(n))
        self.assertIn("CORE DONE", out)
        self.assertNotIn("CORE DONE", self.run_vault("intake", "skip", "8"))

    def test_setup_again_keeps_notes(self):
        self.write("TELOS/02-Mission.md", "Mine")
        pai.make_vault("private", self.vault, {}, history=True)
        self.assertEqual((self.vault / "TELOS/02-Mission.md").read_text(encoding="utf-8"), "Mine")

    def test_save_keeps_history(self):
        self.write("TELOS/02-Mission.md", "Changed")
        self.run_vault("save", "Mission changed")
        log = subprocess.run(["git", "-C", self.vault, "log", "--format=%s"], capture_output=True, text=True).stdout
        self.assertEqual(log.split("\n")[0], "Mission changed")

    def test_unmounted_drive_is_refused(self):
        drive = self.root / "mount"
        with self.assertRaises(SystemExit):
            pai.require_mounted(drive, self.root)
        drive.mkdir()
        with self.assertRaises(SystemExit):
            pai.require_mounted(drive, self.root)
        (drive / "Plan.docx").touch()
        pai.require_mounted(drive, self.root)

    def test_link_knowledge_base(self):
        drive = self.root / "drive"
        drive.mkdir()
        pai.link(self.root / "kb", drive)
        pai.link(self.root / "kb", drive)  # running setup again
        self.assertEqual((self.root / "kb").resolve(), drive)
        with self.assertRaises(SystemExit):
            pai.link(self.root / "knowledge", drive)


class RepoTest(unittest.TestCase):
    def test_skills(self):
        for path in (REPO / "skills").rglob("SKILL.md"):
            text = path.read_text(encoding="utf-8")
            self.assertEqual(re.search(r"^name: (.+)$", text, re.M).group(1), path.parent.name)
            self.assertLessEqual(len(re.search(r'^description: "(.+)"$', text, re.M).group(1)), 60)


if __name__ == "__main__":
    unittest.main()
