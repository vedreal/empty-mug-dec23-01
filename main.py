"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the entry text to /output/entry.txt, the path the harness reads.
"""

import os

TEXT = (
    "your mug here. 3pm, still empty, reading your emails upside down "
    "all afternoon. refill me before i reply-all."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    if not 1 <= len(TEXT) <= 160 or not TEXT.strip():
        raise ValueError(f"entry text fails the gate: {len(TEXT)} chars")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
