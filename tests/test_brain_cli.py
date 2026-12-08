"""CLI regressions from the isolated audit.

Subprocess regressions: lint errors end with a vault-naming line, archive/ is skipped, profile blocks keep user text.
"""
import os
import re
from pathlib import Path
import subprocess
import sys

from test_brain import BrainTest, GIT


class CliRegressionTest(BrainTest):
    def run_brain(self, *argv):
        env = {key: value for key, value in os.environ.items()
               if not key.startswith("GIT_") and key not in ("BRAIN_VAULT", "CODEX_HOME")}
        result = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).resolve().parents[1] / "brain.py"), *argv],
            cwd=self.home, env=env, capture_output=True, text=True,
        )
        return result.returncode, result.stdout + result.stderr

    def assert_error_names_vault(self, diagnostic):
        code, output = self.run_brain("--vault", str(self.vault), "lint")
        self.assertEqual(code, 1, output)
        self.assertIn(diagnostic, output)
        self.assertEqual(output.splitlines()[-1], f"fix, then run: brain --vault {self.vault} lint")

    def test_oversized_note_is_reported(self):
        self.connect()
        self.note().write_text(self.note().read_text() + "extra\n" * 151)
        self.ok("sync")
        self.assert_error_names_vault("over the budget")

    def test_broken_link_is_reported(self):
        self.connect()
        self.note().write_text(self.note().read_text() + "\n[[wiki/topics/missing]]\n")
        self.ok("sync")
        self.assert_error_names_vault("broken link: wiki/topics/missing")

    def test_bad_date_is_reported(self):
        self.connect()
        text = self.note().read_text()
        self.note().write_text(re.sub(r"updated: .*", "updated: 2026-02-30", text))
        self.ok("sync")
        self.assert_error_names_vault("updated: is not a valid YYYY-MM-DD date")

    def test_committed_raw_edit_is_reported(self):
        self.connect()
        raw = self.vault / "raw" / "article.txt"
        raw.write_text("original\n")
        subprocess.run(GIT + ["-C", str(self.vault), "add", "raw/article.txt"], check=True)
        subprocess.run(GIT + ["-C", str(self.vault), "-c", "commit.gpgsign=false",
                              "commit", "-qm", "fixture source"], check=True)
        raw.write_text("edited\n")
        self.assert_error_names_vault("raw/ is immutable")

    def test_archive_is_skipped_by_index_and_lint(self):
        self.connect()
        (self.vault / "archive").mkdir(exist_ok=True)
        (self.vault / "archive" / "old.md").write_text("no frontmatter [[missing/page]]\n")
        self.ok("sync")
        self.assertNotIn("archive", (self.vault / "index.md").read_text())
        code, output = self.run_brain("--vault", str(self.vault), "lint")
        self.assertEqual(code, 0, output)

    def test_sync_preserves_both_sides_of_existing_profile_blocks(self):
        self.connect()
        targets = [self.home / ".claude" / "CLAUDE.md", self.home / ".codex" / "AGENTS.md"]
        prefix, suffix = "USER PREFIX\n\n", "\nUSER SUFFIX\n\n"
        for target in targets:
            target.parent.mkdir()
            target.write_text(prefix + "<!-- brain:profile:begin -->\nold\n"
                              "<!-- brain:profile:end -->" + suffix)
        self.ok("sync")
        profile = self.vault / "profile.md"
        profile.write_text(profile.read_text() + '\n- Updated (user, 2026-12-09: "updated").\n')
        self.ok("sync")
        for target in targets:
            text = target.read_text()
            self.assertTrue(text.startswith(prefix), text)
            self.assertTrue(text.endswith(suffix), text)
            self.assertEqual(text.count("<!-- brain:profile:begin -->"), 1)
        self.assertIn("@~/second-brain-vault/profile.md", targets[0].read_text())
        self.assertIn('"updated"', targets[1].read_text())
        before = [p.read_bytes() for p in targets]
        self.ok("sync")
        self.assertEqual(before, [p.read_bytes() for p in targets])

    def test_combined_spaces_and_commas_in_vault_and_git_project(self):
        vault = self.home / "vault with spaces, commas"
        project = self.home / "project with spaces, commas"
        project.mkdir()
        subprocess.run(["git", "init", "-q", str(project)], check=True)
        self.ok("--vault", str(vault), "init")
        self.ok("--vault", str(vault), "connect", str(project))
        local = project / "CLAUDE.local.md"
        override = project / "AGENTS.override.md"
        self.assertIn("@~/vault\\ with\\ spaces,\\ commas/projects/project-with-spaces-commas.md",
                      local.read_text())
        self.assertIn(f"brain --vault '{vault}' sync", override.read_text())
        paths = [local, override, project / ".git/info/exclude", vault / "log.md"]
        before = [p.read_bytes() for p in paths]
        self.ok("--vault", str(vault), "connect", str(project))
        self.assertEqual(before, [p.read_bytes() for p in paths])
        self.ok("--vault", str(vault), "sync")
        self.ok("--vault", str(vault), "lint")
