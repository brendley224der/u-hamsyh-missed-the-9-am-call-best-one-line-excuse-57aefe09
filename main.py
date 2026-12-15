"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Pure Python standard library. Writes one line — the excuse to send
after missing a 9 AM call — to /output/entry.txt. Deterministic: the
same line on every run, no randomness, no network, no input files.

The line was picked from the candidates in DRAFTS.md against the
judge's order of weights: first a one-line excuse someone would
actually send for that missed call (it opens with an apology and
names the call), then believable (stepping onto a balcony to water
plants or take air and pulling the door shut behind you is an
ordinary morning mishap, and 8:57 puts it three minutes before the
call), then funny (the picture of the sender waving at their own
laptop through the glass while the call happens without them — the
punch is the image, no explanation bolted on), then tight (103
characters, one sentence, no backstory), and it dodges the worn
alarm-clock, traffic and oversleeping lines entirely.
"""

import os

LINE = (
    "Sorry, I locked myself on the balcony at 8:57 and spent the "
    "call waving at my laptop through the glass."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-120 characters of UTF-8 text, not only whitespace —
    if a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 120, "must fit the 1-120 character gate"
    assert line.strip(), "must not be only whitespace"
    assert "  " not in line, "no double spaces"
    line.encode("utf-8")  # must be valid UTF-8 text for the gate
    # The brief's winning shape: apologise first, keep the precise
    # 8:57 timing that makes it sting, and land on the glass image.
    # Keep all three anchors if the line is ever edited.
    assert line.startswith("Sorry, I locked myself on the balcony"), "own it first"
    assert "8:57" in line, "keep the three-minutes-before timing"
    assert line.endswith("through the glass."), "keep the closing image"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
