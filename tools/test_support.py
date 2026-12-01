import json
import tempfile
import unittest
from pathlib import Path

import support

CATALOG = {"hw_goal": "%raised% of %target% for the %device%", "hw_updated": "Updated %date%", "hw_mac_name": "A Mac"}


def written(content: str) -> Path:
    path = Path(tempfile.mkdtemp()) / "support.json"
    path.write_text(content, encoding="utf-8")
    return path


class SupportData(unittest.TestCase):
    def test_absent_or_unreadable_reads_as_none(self):
        self.assertIsNone(support.read(Path("/nonexistent/support.json")))
        self.assertIsNone(support.read(written("{not json")))
        self.assertIsNone(support.read(written('{"devices": []}')))  # no schema

    def test_newer_schema_reads_as_none(self):
        self.assertIsNone(support.read(written(json.dumps({"schema": support.SCHEMA + 1, "devices": []}))))

    def test_unknown_keys_are_skipped(self):
        data = support.read(written(json.dumps({"schema": 1, "future": 1, "devices": [
            {"id": "mac", "name_key": "hw_mac_name", "state": "later", "future": True},
            {"id": "x", "name": "X", "state": "unheard-of"}]})))
        self.assertEqual([d["id"] for d in support.devices(data)], ["mac"])

    def test_without_devices_the_fallback_stays(self):
        self.assertEqual(support.render(None, CATALOG, "FALLBACK"), "FALLBACK")

    def test_goal_needs_a_target(self):
        self.assertIsNone(support.goal({"goal": {"device": "3ds", "raised": 5, "target": None}}))
        self.assertEqual(support.goal({"goal": {"device": "3ds", "raised": 5, "target": 20}})["target"], 20)

    def test_render_shows_state_and_progress(self):
        data = {"schema": 1, "updated": "2026-12-01", "goal": {"device": "3ds", "raised": 50, "target": 200},
                "devices": [{"id": "3ds", "name": "2DS", "state": "next"}]}
        out = support.render(data, CATALOG, "")
        self.assertIn('value="50"', out)
        self.assertIn("{{hw_next}}", out)
        self.assertIn("Updated 2026-12-01", out)


if __name__ == "__main__":
    unittest.main()
