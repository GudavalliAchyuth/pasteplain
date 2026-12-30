import unittest
from pathlib import Path

from pasteplain import clean_text

ROOT = Path(__file__).resolve().parent.parent


class ExampleTests(unittest.TestCase):
    def test_ai_reply_example_matches_clean_version(self):
        before = (ROOT / "examples" / "ai_reply.txt").read_text(encoding="utf-8")
        after = (ROOT / "examples" / "ai_reply.clean.txt").read_text(
            encoding="utf-8"
        )
        result = clean_text(before)
        self.assertEqual(result.text, after)
        self.assertEqual(
            result.summary(),
            "15 fixes (quotes 6, dashes 6, spaces 1, invisible 1, ellipsis 1)",
        )

    def test_clean_example_is_already_clean(self):
        after = (ROOT / "examples" / "ai_reply.clean.txt").read_text(
            encoding="utf-8"
        )
        self.assertFalse(clean_text(after).changed)


if __name__ == "__main__":
    unittest.main()
