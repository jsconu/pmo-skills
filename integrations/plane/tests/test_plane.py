"""Offline package tests. These do not claim model or MCP behavior."""
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import build_plane_skills as plane


class PlaneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = plane.render()
        cls.rows = json.loads(cls.files["catalog.json"])

    def test_coverage(self):
        names = {r["name"] for r in self.rows}
        self.assertEqual(len(names), 26)
        self.assertEqual(names, {p.parent.name for p in plane.SOURCE.glob("*/*/SKILL.md")})
        for r in self.rows:
            self.assertRegex(r["name"], r"^[a-z]+(-[a-z]+)*$")
            self.assertIn(r["file"], self.files["commands.md"])

    def test_copy_blocks(self):
        for r in self.rows:
            with self.subTest(skill=r["name"]):
                blocks = re.findall(r"~~~~text\n(.*?)\n~~~~", self.files[r["file"]], re.S)
                self.assertEqual(len(blocks), 1)
                text = blocks[0]
                self.assertEqual(len(text.encode("utf-16-le")) // 2, r["characters"])
                self.assertLessEqual(r["characters"], 8000)
                self.assertEqual(re.findall(r"\{\{ (\w+) \}\}", text), [r["variable"]])
                self.assertIn("Do not write, send, save or change records.", text)
                self.assertNotIn("decision-log.md", text)
                self.assertNotIn("SKILL.md", text)

    def test_relation_guidance(self):
        for row in self.rows:
            if row["name"] == "ask-justin":
                continue
            text = self.files[row["file"]]
            for rule in ("blocking: [B] means A blocks B", "blocked_by: [B] means B blocks A",
                         "start_before/start_after", "finish_before/finish_after",
                         "outgoing blocked_by means A waits on B", "HTTP 201 with [] is not proof"):
                self.assertIn(rule, text, row["name"])

    def test_router(self):
        router = self.files["skills/ask-justin.md"]
        for row in self.rows:
            if row["name"] != "ask-justin":
                self.assertIn("- /" + row["name"] + ":", router)

    def test_embedded_templates(self):
        for name in ["prep-the-portfolio-review", "check-the-decision"]:
            self.assertIn("Observed outcome | Outcome source", self.files[f"skills/{name}.md"])

    def test_context(self):
        trace = self.files["skills/trace-the-impact.md"]
        self.assertIn("outgoing blocked_by", trace)
        self.assertIn("A cycle end is not a delivery promise", trace)
        self.assertIn("Never treat points as hours", self.files["skills/find-capacity-conflicts.md"])
