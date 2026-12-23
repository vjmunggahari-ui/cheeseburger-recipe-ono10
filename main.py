#!/usr/bin/env python3
"""Print the one-line cheeseburger recipe.

Deterministic: always emits exactly the same single line, both to
stdout and to entry.txt inside the grader output directory
(MAKEFUN_OUTPUT_DIR, default /output). After writing, the file is
read back and verified byte-for-byte against the line.
"""

import os

LINE = (
    "Sear a salted, smashed 45g patty 60s till lacy-edged, flip, "
    "American cheese under a steamy lid 20s; squishy toasted bun, "
    "ketchup, mustard, onion, pickle chips."
)


def self_check(line: str) -> None:
    """Assert the entry is one line within the 160-char limit."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1 to 160 characters"
    assert line.strip() == line, "entry must not pad with whitespace"
    assert "45g" in line, "the line must give the patty weight"
    assert "60s" in line and "20s" in line, "sear and melt timings"
    assert "American cheese" in line, "classic fast-food cheese"
    assert "ketchup, mustard, onion, pickle" in line, "the trimmings"
    assert line.endswith("pickle chips."), "the bite lands last"


def write_entry(line: str) -> str:
    """Write the line to entry.txt in the output dir; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return entry_path


def read_back_check(entry_path: str, line: str) -> None:
    """Read entry.txt back and assert it matches the line exactly."""
    with open(entry_path, "rb") as handle:
        raw = handle.read()
    expected = (line + "\n").encode("utf-8")
    assert raw == expected, "entry.txt read-back does not match the line"
    assert raw.count(b"\n") == 1, "entry.txt must contain exactly one line"
    assert len(raw.decode("utf-8").strip()) <= 160, "over the limit"


def main() -> None:
    self_check(LINE)
    entry_path = write_entry(LINE)
    read_back_check(entry_path, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
