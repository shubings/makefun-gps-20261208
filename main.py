"""The GPS Has No Idea Where You Are — make.fun entry.
Competition: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52
The program writes one line of GPS dialogue into entry.txt.
"""

from os import environ
from pathlib import Path

# The joke lives in the voice: cheerful directions, one confident wrong
# turn by the driver, and a reroute delivered with fading faith.
ENTRY_TEXT = "In 200 metres, turn left. You turned right. Bold. Recalculating... again. I believe in you, but the map is losing faith.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
