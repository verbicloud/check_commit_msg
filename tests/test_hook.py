import unittest

from check_commit_msg.hook import is_valid


class IsValidTest(unittest.TestCase):
    def test_accepts(self):
        for msg in [
            "feat: add x",
            "feat(stacks/network): add flow logs",
            "fix(MAL-708): correct ttl",
            "feat!: drop v1",
            "refactor(api)!: rename field\n\nbody",
            "Merge branch 'main' into x",
            'Revert "feat: x"',
            "fixup! feat: x",
        ]:
            self.assertTrue(is_valid(msg), msg)

    def test_rejects(self):
        for msg in ["", "add x", "feat add x", "feat(): x", "feat:", "feat: ", "wip: x"]:
            self.assertFalse(is_valid(msg), msg)

    def test_strict_description(self):
        self.assertFalse(is_valid("feat: Add x", True))
        self.assertFalse(is_valid("feat: add x.", True))
        self.assertTrue(is_valid("feat: add x", True))
        self.assertTrue(is_valid("feat: Add x.", False))


if __name__ == "__main__":
    unittest.main()
