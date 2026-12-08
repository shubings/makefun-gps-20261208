"""The GPS Has No Idea Where You Are — entry for make.fun bounty
u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.

Writes one line of GPS dialogue to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# Deterministic by construction: fixed text, no network, no randomness.
TEXT = """In 200 metres, turn left. You turned right. Bold. Recalculating... again. I believe in you, but the map is losing faith.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
