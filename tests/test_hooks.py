import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def guard(cmd: str) -> int:
    p = subprocess.run([sys.executable, str(ROOT / "hooks/guard.py")], input=json.dumps({"tool_input": {"command": cmd}}),
                       capture_output=True, text=True)
    return p.returncode


class Guard(unittest.TestCase):
    def test_blocks(self):
        for cmd in ["git add .env", "git add config/credentials.json", "git add -f out/story-001.mp4",
                    "AZURE_SPEECH_KEY=abcd1234efgh5678 python x.py"]:
            self.assertEqual(guard(cmd), 2, cmd)

    def test_allows(self):
        for cmd in ["git add src stories", "git add .env.example", "npx remotion render src/index.ts Episode out/a.mp4",
                    "echo $AZURE_SPEECH_KEY | wc -c"]:
            self.assertEqual(guard(cmd), 0, cmd)


class SessionStart(unittest.TestCase):
    def run_hook(self, registry):
        with tempfile.TemporaryDirectory() as d:
            if registry is not None:
                (Path(d) / "stories").mkdir()
                (Path(d) / "stories/registry.json").write_text(json.dumps(registry), encoding="utf-8")
            p = subprocess.run([sys.executable, str(ROOT / "hooks/session_start.py")], capture_output=True, text=True,
                               env={**os.environ, "CLAUDE_PROJECT_DIR": d})
            return p

    def test_silent_outside_project(self):
        p = self.run_hook(None)
        self.assertEqual((p.returncode, p.stdout), (0, ""))

    def test_board(self):
        p = self.run_hook({"episodes": [{"id": "story-001", "title": "x", "status": "qa-passed"},
                                        {"id": "story-009", "title": "y", "status": "pitched"}]})
        ctx = json.loads(p.stdout)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("story-001 [qa-passed]", ctx)
        self.assertNotIn("story-009", ctx.split("\n", 1)[1])


if __name__ == "__main__":
    unittest.main()
