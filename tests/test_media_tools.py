import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "core"))
from media_tools import tool


class MediaTools(unittest.TestCase):
    def test_prefer_private_install_then_path(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, {"HOME": folder, "PATH": folder}):
            name = "test-media-command"
            fallback = Path(folder) / name
            fallback.touch(mode=0o700)
            self.assertEqual(tool(name), str(fallback))
            local = Path(folder) / "tinyTV/tools/bin" / name
            local.parent.mkdir(parents=True)
            local.touch(mode=0o700)
            self.assertEqual(tool(name), str(local))

    def test_missing_tool_names_the_command(self):
        with self.assertRaisesRegex(FileNotFoundError, "missing-test-command"):
            tool("missing-test-command")


if __name__ == "__main__":
    unittest.main()
