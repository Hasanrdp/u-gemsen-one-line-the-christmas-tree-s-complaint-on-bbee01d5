"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint to /output/entry.txt.
The line gives the tree a tired, specific grievance -- weeks holding
ornaments, a star and 300 lights -- and saves its twist for the last
words: it watched Dad wrap "Santa's" presents at 2 a.m. and kept the
secret, so the kids should ask him why he is yawning.
"""

import hashlib
import os

# Pinned output: the exact bytes written to /output/entry.txt.
EXPECTED_BYTES = 170
EXPECTED_SHA256 = "843a11319b4c1e6a06e698c979e52d391b37122b8f1bb94faa6ed3451a05f57c"

LINE = (
    "I've held your ornaments, star and 300 lights for weeks, "
    "watched Dad wrap 'Santa's' presents at 2 a.m. beneath me, "
    "and said nothing \u2014 so kids, ask him why he's yawning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
