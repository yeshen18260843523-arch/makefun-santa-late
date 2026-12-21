"""Santa arrives at the door, parcel in hand, with his excuse ready.

The whole entry is the single sentence below; this module simply checks
that it still reads like something Santa would say and writes it out
exactly as the contest expects.
"""

import os
from pathlib import Path

DOORSTEP_EXCUSE = (
    "Sorry I'm late — the elves unionized at midnight, so I had to "
    "gift-wrap your present myself and I still have tape stuck to my beard."
)


def inspect_the_excuse(text):
    """Raise ValueError unless the excuse is fit to say at the door."""
    if "\n" in text or "\r" in text:
        raise ValueError("Santa gets one line at the door, not a speech")
    if not 90 <= len(text) <= 145:
        raise ValueError("excuse length drifted outside the comic sweet spot")
    if not text.startswith("Sorry I'm late"):
        raise ValueError("a late Santa apologises before he explains")
    if "elves" not in text or "beard" not in text:
        raise ValueError("the workshop and the beard both have to show up")
    if not text.endswith("."):
        raise ValueError("the excuse needs its full stop to land")
    if "#" in text or "http" in text:
        raise ValueError("no hashtags or links on a doorstep apology")


def deliver():
    inspect_the_excuse(DOORSTEP_EXCUSE)
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(DOORSTEP_EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
