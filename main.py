#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line - make.fun entry.

Writes one line of plain text to /output/entry.txt: the cat's name and
why it is called that.

The name is Miso, and the reason is the accident that named her: on her
first night home she climbed into the soup pot, curled up inside it, and
refused to come out. The name follows the incident, not the other way
round - a soup-pot cat gets a soup name. One concrete moment, one
specific cat: you can see her in the pot. Short and honest, no invention
beyond the one true story the line tells.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-280 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Miso, because on her first night home she climbed into the soup "
    "pot, curled up, and refused to come out."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-280")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    if "\n" in LINE.strip():
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read back and verify: the file the judge reads must be exactly
    # the line, nothing more.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt round-trip mismatch"
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
