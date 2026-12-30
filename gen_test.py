"""Tests for gen.py. Run with: python3 -m unittest gen_test"""
import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import gen


class BundleInputsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        patcher = mock.patch.object(gen, "SCRIPT_DIR", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)
        # A git hook sets GIT_DIR and GIT_INDEX_FILE: without this, the commands below would act on the real repository.
        env = mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        for name in [n for n in os.environ if n.startswith("GIT_")]:
            del os.environ[name]

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def git(self, *args):
        identity = ["-c", "user.name=test", "-c", "user.email=test@example.org", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", *identity, *args], cwd=self.root, check=True, capture_output=True)

    def make_repo(self):
        self.write(".gitignore", "/os\ntest*\n")
        self.write("README.md", "public readme")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "init")
        self.write("os/notes.md", "ignored notes")
        self.write("test_draft.md", "ignored draft")
        self.write("draft.md", "new file")

    def bundle(self, since=None):
        directory_map, sources, count, _ = gen.gather_repo_data(self.root, ["all"], since)
        return directory_map + sources, count

    def test_gitignored_files_stay_out(self):
        self.make_repo()
        text, _ = self.bundle()
        self.assertIn("public readme", text)
        self.assertIn("new file", text)
        for ignored in ("os/notes.md", "ignored notes", "test_draft.md", "ignored draft"):
            self.assertNotIn(ignored, text)

    def test_works_outside_a_git_checkout(self):
        self.write("README.md", "public readme")
        self.assertIn("public readme", self.bundle()[0])

    def test_copy_ignored_by_a_parent_repository_is_still_bundled(self):
        self.make_repo()
        self.write("os/copy/README.md", "copied readme")
        text = gen.gather_repo_data(self.root / "os" / "copy", ["all"], None)[1]
        self.assertIn("copied readme", text)

    def test_stops_when_git_cannot_list_files_in_a_checkout(self):
        self.write("README.md", "public readme")
        self.write(".git", "gitdir: missing")
        with self.assertRaises(SystemExit):
            self.bundle()

    def test_since_unknown_ref_stops(self):
        self.make_repo()
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
            self.bundle(since="no-such-ref")
        self.assertIn("no-such-ref", str(caught.exception))

    def test_since_dirty_selects_new_files_only(self):
        self.make_repo()
        text, count = self.bundle(since="dirty")
        self.assertEqual(count, 1)
        self.assertIn("### `draft.md`", text)


if __name__ == "__main__":
    unittest.main()
