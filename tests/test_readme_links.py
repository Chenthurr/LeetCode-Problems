import tempfile
import unittest
from pathlib import Path

from scripts.check_readme_links import find_broken_links


class ReadmeLinkTests(unittest.TestCase):
    def test_accepts_existing_main_branch_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "0001-two-sum").mkdir()
            text = "https://github.com/Chenthurr/LeetCode-Problems/tree/main/0001-two-sum"
            self.assertEqual(find_broken_links(text, Path(directory)), [])

    def test_rejects_master_branch_link(self):
        text = "https://github.com/Chenthurr/LeetCode-Problems/tree/master/solution"
        self.assertEqual(len(find_broken_links(text, Path("/tmp"))), 1)

    def test_rejects_missing_solution_directory(self):
        text = "https://github.com/Chenthurr/LeetCode-Problems/tree/main/missing"
        self.assertEqual(len(find_broken_links(text, Path("/tmp"))), 1)

    def test_ignores_unrelated_links(self):
        self.assertEqual(find_broken_links("https://example.com/tree/main/x", Path("/tmp")), [])


if __name__ == "__main__":
    unittest.main()
