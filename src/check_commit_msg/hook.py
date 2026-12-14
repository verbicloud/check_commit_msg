import argparse
import re
import sys
from pathlib import Path


class ColorText:
    red = '\033[91m'
    END = '\033[0m'
    yellow = '\033[93m'
    cyan = '\033[96m'

    def format(string, color):
        return f"{getattr(ColorText, color)}{string}{ColorText.END}"


ERROR_MESSAGE = "❌ ERROR: Commit message must follow conventional commits: type(scope)!: description"
INSTRUCTION = """Version Bump Triggers:
  - fix: Bug fixes (patch version bump)
  - feat: New features (minor version bump)
  - perf: Performance improvements (patch version bump by default)

No Version Bump:
  - docs: Documentation only changes
  - style: Code style changes (formatting, missing semicolons, etc.)
  - refactor: Code refactoring without fixing bugs or adding features
  - test: Adding or updating tests
  - build: Changes to build system or dependencies
  - ci: CI/CD changes
  - chore: Other changes that don't modify src or test files
  - revert: Reverting previous commits

Your commit message:"""

OPTIONS = [
    "fix",
    "feat",
    "docs",
    "style",
    "refactor",
    "perf",
    "test",
    "build",
    "ci",
    "chore",
    "revert",
]


SKIP = re.compile(r'^(Merge |Merged |Revert "|(fixup|squash)!)')
SUBJECT = re.compile(
    rf"^(?P<type>{'|'.join(OPTIONS)})(\([^)]+\))?!?: (?P<desc>\S.*)$",
    re.IGNORECASE,
)


def is_valid(message, strict_description=False):
    """Check the subject line: type(scope)!: description.

    Merge, revert and fixup/squash messages are skipped. With strict_description the
    description must not start with an uppercase letter or end with a period.
    """
    if SKIP.match(message):
        return True
    match = SUBJECT.match(message.splitlines()[0] if message else "")
    if not match:
        return False
    desc = match.group("desc")
    return not (strict_description and (desc[0].isupper() or desc.endswith(".")))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict-description", action="store_true")
    parser.add_argument("commit_msg_file", type=Path)
    args = parser.parse_args(argv)

    message = args.commit_msg_file.read_text().strip()
    if is_valid(message, args.strict_description):
        sys.exit(0)

    print(ColorText.format(ERROR_MESSAGE, "red"))
    print(ColorText.format(INSTRUCTION, "yellow"))
    print(message)
    sys.exit(1)


if __name__ == "__main__":
    main()
