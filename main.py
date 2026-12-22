#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to entry.txt.

The tag is signed by the fish who kept a lost ring for 52 years;
returning it is only the setup, claiming the weekends is the punch.
"""
import os
from pathlib import Path

SENDER = "From: The fish."
RECIPIENT = "To: Grandma."
RETURNED = "Grandpa returned your 1974 ring."
KEPT = "I kept it 52 years."
CLAIM = "Tell him weekends are mine."


def compose_tag():
    tag = " ".join([RECIPIENT, SENDER, RETURNED, KEPT, CLAIM])
    if len(tag) > 120:
        raise ValueError("tag exceeds 120 characters")
    if "\n" in tag or tag.strip() != tag:
        raise ValueError("tag must be one clean line")
    if "1974" not in tag or "52 years" not in tag:
        raise ValueError("exact details missing")
    if not tag.endswith(CLAIM):
        raise ValueError("custody claim must land last")
    if not tag.startswith(RECIPIENT + " " + SENDER):
        raise ValueError("tag must open To/From with the fish signing")
    return tag


def main():
    tag = compose_tag()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(tag, encoding="utf-8")
    print("wrote entry.txt (%d chars)" % len(tag))


if __name__ == "__main__":
    main()
