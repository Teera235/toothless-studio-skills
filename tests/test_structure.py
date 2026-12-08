import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert m, f"{path} has no frontmatter"
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


class Structure(unittest.TestCase):
    def test_manifests_parse_and_agree(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertEqual(plugin["version"], market["plugins"][0]["version"])
        changelog = (ROOT / "CHANGELOG.md").read_text()
        self.assertIn(f"## {plugin['version']}", changelog)

    def test_skills_named_like_their_folder(self):
        skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(len(skills), 7)
        for d in skills:
            fm = frontmatter(d / "SKILL.md")
            self.assertEqual(fm["name"], d.name)
            self.assertGreater(len(fm["description"]), 80, d.name)

    def test_install_lists_every_skill(self):
        install = (ROOT / "install.sh").read_text()
        for d in (ROOT / "skills").iterdir():
            if d.is_dir():
                self.assertIn(d.name, install)

    def test_agents_and_commands_have_frontmatter(self):
        for p in (ROOT / "agents").glob("*.md"):
            fm = frontmatter(p)
            self.assertEqual(fm["name"], p.stem)
            self.assertNotIn("Write", fm.get("tools", ""), "reviewer agents must not write")
        for p in (ROOT / "commands").glob("*.md"):
            self.assertIn("description", frontmatter(p))

    def test_hooks_reference_existing_files(self):
        hooks = json.loads((ROOT / "hooks/hooks.json").read_text())
        for event in hooks["hooks"].values():
            for entry in event:
                for h in entry["hooks"]:
                    rel = re.search(r"\$\{CLAUDE_PLUGIN_ROOT\}/(\S+?)\"", h["command"]).group(1)
                    self.assertTrue((ROOT / rel).exists(), rel)

    def test_no_secrets_or_roblox_tags(self):
        for p in ROOT.rglob("*"):
            if p.is_file() and p.suffix in {".md", ".py", ".json", ".sh"} and "tests" not in p.parts:
                t = p.read_text(encoding="utf-8")
                self.assertNotRegex(t, r"(?i)(api[_-]?key|secret)\s*=\s*['\"]?[A-Za-z0-9]{16,}", p)
                self.assertNotRegex(t, r"(?<!ห้ามใช้ )(?<!Never `)#roblox(?!`)", p)


if __name__ == "__main__":
    unittest.main()
