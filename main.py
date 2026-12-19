"""Write a one-line explanation of a modern job for Grandma.

The entry must be a single line of 1-200 characters and at most 25 words.
It is written to /output/entry.txt and printed to stdout.
"""

from pathlib import Path

LINE = "Grandma, I'm a prompt engineer: I politely argue with a robot until it does my homework."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200
MAX_WORDS = 25


def validate(line: str) -> None:
    """Assert every bounty constraint, with a message naming the failure."""
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit is {MAX_CHARS}"
    words = line.split()
    assert 1 <= len(words) <= MAX_WORDS, f"line is {len(words)} words, limit is {MAX_WORDS}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "\t" not in line and "  " not in line, "line must use single spaces only"
    assert line.isascii() and line.isprintable(), "line must be printable ASCII"
    assert line[-1] in ".!?", "line must end with terminal punctuation"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify what actually landed on disk.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written file does not match the validated line"
    validate(written.rstrip("\n"))

    print(LINE)


if __name__ == "__main__":
    main()
