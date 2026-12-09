"""Describe Your Cat in One Line.

Builds one original one-line description of a cat and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministic, no clock,
no network, no randomness.

The cat: a landlord who never fixes anything, inspecting breakfast
from the windowsill, charging rent in headbutts at 3am, and evicting
the narrator from his own chair with a single withering stare.
One concrete household tyrant, one vivid habit per clause.
"""

import os

ROLE = "My cat runs this house like a landlord who never fixes anything"
INSPECTION = "she inspects my breakfast from the windowsill"
RENT = "charges rent in headbutts at 3am"
EVICTION = "evicts me from my own chair with a single withering stare"

MIN_WORDS = 20
MAX_WORDS = 45
MIN_CHARS = 100
MAX_CHARS = 300


def build_line():
    """Assemble the description from its clauses, joining each in turn."""
    segments = [
        ROLE + ": ",
        INSPECTION + ", ",
        RENT + ", and ",
        EVICTION + ".",
    ]
    return "".join(segments)


def check_line(line):
    """Verify the required properties from the finished line itself."""
    words = line.split()
    assert "\n" not in line, "description must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert MIN_WORDS <= len(words) <= MAX_WORDS, "word count %d out of range" % len(words)
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "char count %d out of range" % len(line)
    assert line.endswith("."), "line must end with a full stop"
    assert line.count(".") == 1, "one sentence, one full stop"
    assert "  " not in line, "no doubled spaces"
    assert "landlord" in line, "the landlord role must survive assembly"
    assert "3am" in line, "the 3am rent habit must survive assembly"
    for clause in (ROLE, INSPECTION, RENT, EVICTION):
        assert clause in line, "clause missing from finished line: %s" % clause
    assert line.startswith("My cat"), "line must open on the cat"
    assert line.count(":") == 1, "one colon, after the landlord role"
    return len(words), len(line)


def output_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else beside main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    return os.path.join(out_dir, "entry.txt")


def main():
    line = build_line()
    words, chars = check_line(line)
    print(line)
    print("words=%d chars=%d" % (words, chars))
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == line + "\n", "entry.txt read-back mismatch"
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
