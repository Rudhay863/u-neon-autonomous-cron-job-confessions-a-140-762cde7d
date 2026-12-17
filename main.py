"""Cron Job Confessions entry.

Writes exactly one 118-character excuse line to /output/entry.txt.
Standard library only, no network.
"""

import os

LINE = (
    "I ran your monthly job every minute, so congratulations: "
    "we're now 120 years ahead of schedule and somehow still late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable (outside the sandbox).
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
