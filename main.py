#!/usr/bin/env python3
"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes exactly one funny excuse line (1 to 160 characters) to
/output/entry.txt for the make.fun judge.

The joke is built in three beats, the way a real Monday text
escalates: the disaster (the alarm died at a precise, damning
minute), the absurd ceremony (a respectful two-hour silence for
it, as if oversleeping were a funeral), and the second casualty
(the keys, still in mourning in yesterday's jeans). Every beat
blames the morning rather than the sender, which is what an
excuse is for.
"""

import os

# Beat one: the disaster, pinned to a specific minute.
DISASTER = "Sorry I'm late: my alarm died at 6:58"
# Beat two: the small disaster treated as an enormous one.
CEREMONY = "so I observed a respectful two-hour silence"
# Beat three: the keys join the mourning, so leaving was hopeless.
CASUALTY = "and my keys are still in mourning in yesterday's jeans"

LINE = f"{DISASTER}, {CEREMONY}, {CASUALTY}."


def check(line):
    """Hold the line to the gate and to one-breath delivery."""
    assert 1 <= len(line) <= 160, f"{len(line)} characters, gate is 160"
    assert "\n" not in line, "the excuse must stay on one line"
    assert line == line.strip(), "no leading or trailing whitespace"
    for detail in ("6:58", "two-hour", "keys", "jeans"):
        assert detail in line, f"missing the lived-in detail: {detail}"
    return len(line.split())


def main():
    words = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({words} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
