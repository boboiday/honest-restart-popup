#!/usr/bin/env python3
"""Emit the one-line restart popup that finally tells the truth.

Nine snoozes, an unsaved deck, forty-seven tabs and a client call four
minutes out: the popup owns its timing, then presents two buttons that
are secretly the same button. Pure standard library, fully offline.
"""

import os

ENTRY = (
    "Restart required to install updates. You snoozed us 9 times, so: "
    "unsaved deck, 47 tabs, client call in 4 minutes — live. "
    "[Restart now] [Also now]"
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        # Local run without permission to create /output: fall back to
        # an output folder beside this script so testing still works.
        here = os.path.dirname(os.path.abspath(__file__))
        fallback = os.path.join(here, "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
