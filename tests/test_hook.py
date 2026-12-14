import sys
import tempfile
import unittest
import unittest.mock

from check_commit_msg.hook import main


def exit_code(message, *flags):
    with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
        f.write(message)
        f.flush()
        with unittest.mock.patch.object(sys, "argv", ["hook", *flags, f.name]), unittest.mock.patch("builtins.print"):
            try:
                main()
                return 0
            except SystemExit as e:
                return e.code


class HookTest(unittest.TestCase):
    def test_accepts(self):
        for msg in ["feat: x", "feat(a/b): x", "fix(MAL-1)!: x", "Merge branch 'x'", 'Revert "x"', "fixup! x"]:
            self.assertEqual(exit_code(msg), 0, msg)

    def test_rejects(self):
        for msg in ["", "x", "feat x", "feat(): x", "wip: x"]:
            self.assertEqual(exit_code(msg), 1, msg)

    def test_strict_description(self):
        for msg in ["feat: Add x", "feat: add x.", "feat(a:b): Add x"]:
            self.assertEqual(exit_code(msg, "--strict-description"), 1, msg)
            self.assertEqual(exit_code(msg), 0, msg)
        self.assertEqual(exit_code("feat(a:b): add x\n\nBody.", "--strict-description"), 0)


if __name__ == "__main__":
    unittest.main()
