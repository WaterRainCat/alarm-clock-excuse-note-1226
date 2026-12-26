#!/usr/bin/env python3
"""Write the alarm-clock excuse note to the output directory.

The line is fixed so two grading runs produce byte-identical output.
It is well inside the 200-character gate.
"""
import os

LINE = (
    "Excuse note: I rang at 7:00, he hit snooze nine times, then asked me "
    "to tell his boss the traffic did it. I am a clock, not an accomplice. "
    "Yet. \u2014 signed, the clock, still ringing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run outside the grader sandbox: fall back to ./output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
