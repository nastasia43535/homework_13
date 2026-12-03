import unittest
from tags import normalize_tag


class TagTests(unittest.TestCase):
    def test_uppercase(self):
        self.assertEqual(normalize_tag("PYTHON"), "python")

    def test_ready_tag(self):
        self.assertEqual(normalize_tag("git"), "git")

    def test_strip_surrounding_spaces(self):
        self.assertEqual(normalize_tag("  Python  "), "python")

    def test_blank_after_strip_raises(self):
        with self.assertRaises(ValueError):
            normalize_tag("    ")


if __name__ == "__main__":
    unittest.main()