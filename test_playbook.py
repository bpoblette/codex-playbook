import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import playbook


class ReleaseTests(unittest.TestCase):
    def test_project_pins(self):
        with tempfile.TemporaryDirectory() as folder:
            src, a, b = [Path(folder).resolve() / s for s in ("source", "a", "b")]
            for root in (src, a, b):
                root.mkdir()
                playbook.git(root, "init", "-q")
            for name in ("skills", ".codex-plugin"):
                shutil.copytree(playbook.SOURCE / name, src / name)
            rules = src / "rules.md"
            manifest = src / ".codex-plugin/plugin.json"

            def release(version):
                rules.write_text("Rules " + version)
                manifest.write_text(json.dumps({"version": version}))
                playbook.git(src, "add", ".")
                playbook.git(src, "-c", "user.name=Fixture", "-c",
                             "user.email=test@example.invalid", "-c", "commit.gpgSign=false",
                             "commit", "-qm", version)
                playbook.git(src, "-c", "tag.gpgSign=false", "tag", "v" + version)

            with patch.object(playbook, "SOURCE", src):
                release("1.0.0")
                doc = a / "AGENTS.md"
                doc.write_text("Local rules")
                playbook.install(a, "v1.0.0")
                self.assertEqual(doc.read_text(), "Local rules")
                for root in (a, b):
                    playbook.install(root, "v1.0.0", True)
                release("1.1.0")
                rules.write_text("unreleased")
                playbook.install(a, "v1.1.0", True)
                playbook.install(a, "v1.1.0", True)
                self.assertIn("Rules 1.1.0", doc.read_text())
                self.assertEqual(doc.read_text().count("Local rules"), 1)
                self.assertNotIn("unreleased", doc.read_text())
                self.assertIn("Rules 1.0.0", (b / "AGENTS.md").read_text())
                playbook.install(a, "v1.0.0", True)
                self.assertIn("Rules 1.0.0", doc.read_text())
                next(a.glob(".agents/skills/*/SKILL.md")).write_text("custom")
                with self.assertRaises(SystemExit):
                    playbook.install(a, "v1.1.0", True)
                self.assertIn("Rules 1.0.0", doc.read_text())
                with self.assertRaises(SystemExit):
                    playbook.install(b, "main", True)
