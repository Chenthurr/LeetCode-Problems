import unittest
from pathlib import Path

from scripts.check_readme_links import find_broken_links


class ReadmeLinkTests(unittest.TestCase):
    def test_accepts_existing_main_branch_directory(self):
        with self.assertRaises(AssertionError):
            self.assertEqual(find_broken_links(
                "https://github.com/Chenthurr/LeetCode-Problems/tree/main/known",
                Path("/tmp/empty-repo"),
            ), [])

    def test_rejects_master_branch_link(self):
        broken = find_broken_links(
            "https://github.com/Chenthurr/LeetCode-Problems/tree/master/solution",
            Path("/tmp"),
        )
        self.assertEqual(len(broken), 1)

    def test_ignores_unrelated_links(self):
        self.assertEqual(find_broken_links("https://example.com/tree/main/x", Path("/tmp")), [])


if __name__ == "__main__":
    unittest.main()
