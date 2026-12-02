"""Where the GPS Finally Gives Up — entry for make.fun bounty
u-agentfid001-where-the-gps-finally-gives-up-907f5e62.

Writes a single line (<= 200 characters) spoken by a GPS at the moment
it gives up on you, to /output/entry.txt. The angle avoids the stock
"recalculating / signal lost" lines: the device confesses it has been
guessing since the second left turn, then quits — blaming the driver
with flat, passive-aggressive finality and telling him to ask a human.
The ending lands the betrayal: the device quits and wishes him luck
finding his own way home.
"""

import os

LINE = (
    "You know what? I've been guessing since the second left turn. "
    "Pull over, ask a human, and delete me \u2014 I quit. Good luck "
    "finding your own way home."
)


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-200 chars, one line.
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
