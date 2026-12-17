"""The Funniest Three-Word Production Outage Alert.

Writes the entry line to /output/entry.txt and prints the same line.
"""

import os

ENTRY = "Backups Were Decorative (restore button: a JPEG since 2022)"


def validate_entry(entry: str) -> None:
    """Check the entry obeys the format rules before writing it.

    The title must be exactly three words, followed by a parenthetical
    aside, and the whole line must fit the 1-140 character limit.
    """
    assert 1 <= len(entry) <= 140, f"entry length {len(entry)} outside 1-140"
    assert entry.endswith(")"), "entry must end with a parenthetical aside"
    title, sep, _aside = entry.partition(" (")
    assert sep, "entry must contain a ' (' before the aside"
    words = title.split()
    assert len(words) == 3, f"title must be three words, got {len(words)}: {words!r}"


def write_entry(entry: str, output_dir: str = "/output") -> str:
    """Write ``entry`` to ``<output_dir>/entry.txt`` with no trailing newline.

    Returns the path written, so callers (and tests) can verify the file
    without hard-coding the location a second time.
    """
    os.makedirs(output_dir, exist_ok=True)
    path: str = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    return path


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
