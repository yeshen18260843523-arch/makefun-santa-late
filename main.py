"""Santa's Late Delivery Excuse.

A rooftop logistics mishap, compressed into a single apologetic line.
The joke leans on mundane parking trouble colliding with North Pole
transport, then lands on an argument Santa was never going to win.
"""

import os

ROOFTOP_APOLOGY = (
    "Sorry I'm late — your neighbor's roof had no chimney, so I had to "
    "parallel-park eight reindeer and argue with a very confident garden gnome."
)


def check_reindeer_manifest(text):
    """Sanity-check the apology before it leaves the sleigh."""
    if "\n" in text.strip():
        raise SystemExit("santa entry must stay on one line")
    if not 100 <= len(text) <= 160:
        raise SystemExit(f"santa entry length {len(text)} outside 100-160")
    for required in ("reindeer", "garden gnome"):
        if required not in text:
            raise SystemExit(f"santa entry is missing {required!r}")
    # Distinctive guard: exactly one chimney was unavailable, and the
    # apology must close with a full stop rather than trailing off.
    if text.count("chimney") != 1 or not text.endswith("gnome."):
        raise SystemExit("santa entry lost its chimney or its closing beat")
    return text


def deliver_to_rooftop(text):
    """Write the entry where the judge expects it, with a local fallback."""
    payload = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fallback:
            fallback.write(payload)


if __name__ == "__main__":
    deliver_to_rooftop(check_reindeer_manifest(ROOFTOP_APOLOGY))
