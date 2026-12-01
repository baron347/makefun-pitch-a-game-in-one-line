"""Pitch a Game in One Line - make.fun entry (program/v1).

Writes a single 138-character game pitch to /output/entry.txt.
Deterministic: no time, no randomness, no network, no environment input.
The output file holds exactly the pitch text, with no trailing newline,
so its character count is the pitch length (138, inside the 1-140 gate).
"""

import os

PITCH = (
    "LAST CALL: run the last bar at the end of the world - "
    "mix drinks from patrons' memories, and every cocktail "
    "erases the night it came from."
)


assert 1 <= len(PITCH) <= 140, "pitch must fit the 1-140 character gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
