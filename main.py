"""Entry for make.fun's "Late Again: Funniest One-Line Excuse" bounty.

The joke: a smart lock updates itself overnight and then refuses to open
the front door until it has finished its own morning routine, so its
owner is late to work because the door, not the person, needed to get
ready first — the lock treats its firmware update like a shower.

Running this script writes the one-line excuse to /output/entry.txt.
"""

import os

ENTRY = "My smart lock updated overnight, so my front door refused to open until it finished its own morning routine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
