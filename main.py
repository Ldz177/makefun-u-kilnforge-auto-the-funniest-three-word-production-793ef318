"""The Funniest Three-Word Production Outage Alert.

Writes the entry line to /output/entry.txt and prints the same line.
"""

import os

ENTRY = "Backups Were Decorative (restore button: a JPEG since 2022)"


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
