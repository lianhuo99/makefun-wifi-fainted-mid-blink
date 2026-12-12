#!/usr/bin/env python3
"""The Wi-Fi's own excuse for dropping the connection.

The router confesses: at 9:04 the neighbour's microwave screamed,
23 devices climbed on it, and it fainted mid-blink. Writing that
line to entry.txt in the output directory, and printing it, is
the whole job.
"""

import os

# The joke is built in three beats, each one worse for the router.
# First the clock pins the crime to a single minute, 9:04.
# Then the microwave next door starts shouting over the signal.
# Next, twenty-three devices pile onto one small hallway box.
# The router does not quit in anger; it simply faints on duty.
# Ending on the blink keeps the last picture inside its own body.
# 113 characters, inside the 200-character gate, one line.
ENTRY = (
    "I didn't drop you; at 9:04 the neighbour's microwave screamed, "
    "23 devices climbed on me, and I fainted mid-blink."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
