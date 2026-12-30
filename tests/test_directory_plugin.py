"""Checks for the plugin folder submitted to the Anthropic plugin directory."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools import aiea


def copy_sources(root: Path) -> None:
    shutil.copytree(aiea.ROOT / ".claude-plugin", root / ".claude-plugin")
    shutil.copytree(aiea.SKILLS_ROOT, root / ".agents/skills")
    shutil.copy2(aiea.ROOT / "LICENSE", root / "LICENSE")


class DirectoryPluginTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_committed_folder_matches_its_sources(self):
        self.assertEqual(aiea.directory_plugin_errors(aiea.ROOT), [])

    def test_folder_holds_only_file_types_the_directory_accepts(self):
        folder = aiea.ROOT / aiea.DIRECTORY_PLUGIN_DIR
        for path in folder.rglob("*"):
            if path.is_file():
                relative = path.relative_to(folder).as_posix()
                with self.subTest(path=relative):
                    self.assertIsNone(aiea._directory_file_type_error(relative))

    def test_manifest_uses_default_skills_layout_and_every_skill_is_present(self):
        files = aiea.directory_plugin_files(aiea.ROOT)
        plugin = json.loads(files[".claude-plugin/plugin.json"])
        self.assertNotIn("skills", plugin)
        self.assertEqual(plugin["name"], aiea.PLUGIN_NAME)
        skills, errors = aiea.load_skills()
        self.assertEqual(errors, [])
        for skill in skills:
            self.assertIn(f"skills/{skill.name}/SKILL.md", files)

    def test_refused_and_restricted_files_are_reported(self):
        for relative in ("AGENTS.md", "skills/x/CLAUDE.md", "skills/x/claude.local.md",
                         ".claude/rules/x.md", "index.js", "tool.mjs", "run.py", "Makefile"):
            with self.subTest(path=relative):
                self.assertIsNotNone(aiea._directory_file_type_error(relative))
        for relative in ("README.md", "LICENSE", "skills/x/SKILL.md", ".claude-plugin/icon.png"):
            with self.subTest(path=relative):
                self.assertIsNone(aiea._directory_file_type_error(relative))

    def test_drift_extra_files_and_missing_folder_are_reported_and_regenerated(self):
        copy_sources(self.root)
        self.assertTrue(aiea.directory_plugin_errors(self.root))
        aiea.write_directory_plugin(self.root)
        self.assertEqual(aiea.directory_plugin_errors(self.root), [])

        folder = self.root / aiea.DIRECTORY_PLUGIN_DIR
        (folder / "index.js").write_text("export {};\n")
        skill = folder / "skills/aiea-bootstrap/SKILL.md"
        skill.write_text(skill.read_text() + "edited by hand\n")
        errors = aiea.directory_plugin_errors(self.root)
        self.assertTrue(any("index.js" in error for error in errors))
        self.assertTrue(any("aiea-bootstrap/SKILL.md" in error for error in errors))

        aiea.write_directory_plugin(self.root)
        self.assertEqual(aiea.directory_plugin_errors(self.root), [])
        self.assertFalse((folder / "index.js").exists())

    def test_windows_line_endings_are_not_drift(self):
        copy_sources(self.root)
        aiea.write_directory_plugin(self.root)
        manifest = self.root / aiea.DIRECTORY_PLUGIN_DIR / ".claude-plugin/plugin.json"
        manifest.write_bytes(manifest.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(aiea.directory_plugin_errors(self.root), [])


if __name__ == "__main__":
    unittest.main()
