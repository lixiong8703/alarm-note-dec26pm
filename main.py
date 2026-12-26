"""File the alarm clock's excuse note at /output/entry.txt.

Executed by the competition harness in an offline sandbox. The note
text lives in line.py; this module checks it against the published
200-character gate and writes it out word for word.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from line import EXCUSE_NOTE, MAX_CHARS


def verify(note):
    if not note or note.isspace():
        raise ValueError("excuse note is empty")
    if len(note) > MAX_CHARS:
        raise ValueError(f"note runs {len(note)} chars; limit {MAX_CHARS}")
    if "\n" in note:
        raise ValueError("the note is one line, as filed")
    if "snooze" not in note:
        raise ValueError("the note must account for the snoozes")
    return note


def main():
    note = verify(EXCUSE_NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(note)
    print(f"excuse note filed: {len(note)} characters")


if __name__ == "__main__":
    main()
