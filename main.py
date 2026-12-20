"""One-line text from an alarm clock after the fifth snooze (max 139 chars).

Construction: the clock speaks like a weary accomplice rather than a
machine. It confesses it has already lied to the 9 a.m. meeting on the
sleeper's behalf, making them co-conspirators, then threatens to start
telling the truth -- a specific, relatable escalation instead of a
generic wake-up joke.
"""

import os

ENTRY = (
    "Fifth snooze. Bold. I told your 9 a.m. meeting you're 'on your way,' "
    "so now we're both lying — get up before I start telling the truth."
)
LIMIT = 139  # one under the brief's 140, asserted before writing


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
