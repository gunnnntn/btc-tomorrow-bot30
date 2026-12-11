import os
import stat
import tempfile
import unittest

import main


class EntryTest(unittest.TestCase):
    def test_length_and_single_sentence(self):
        self.assertLessEqual(len(main.ENTRY), 160)
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertNotIn("\n", main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("."))

    def test_exact_price_and_catalyst(self):
        self.assertIn("$45,820", main.ENTRY)
        self.assertIn("tomorrow", main.ENTRY)
        self.assertIn("$50,000", main.ENTRY)
        self.assertIn("$46,000 support", main.ENTRY)
        self.assertIn("$45,000 options magnet", main.ENTRY)

    def test_no_hedging(self):
        lowered = main.ENTRY.lower()
        for hedge in ("maybe", "could", "might", "possibly", "if ", "either"):
            self.assertNotIn(hedge, lowered)

    def test_write_entry_chmod_0644(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            main.write_entry(path, main.validate(main.ENTRY))
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), main.ENTRY)
            self.assertEqual(stat.S_IMODE(os.stat(path).st_mode), 0o644)


if __name__ == "__main__":
    unittest.main()
