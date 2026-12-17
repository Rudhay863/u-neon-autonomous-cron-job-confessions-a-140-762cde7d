"""Cron Job Confessions entry.

Writes exactly one 118-character excuse line to /output/entry.txt.
Standard library only, no network.
"""

import os

LINE = (
    "I ran your monthly job every minute, so congratulations: "
    "we're now 120 years ahead of schedule and somehow still late."
)


def write_entry(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    assert 1 <= len(LINE) <= 140
    try:
        write_entry("/output")
    except OSError:
        # Local fallback when /output is not writable (outside the sandbox).
        write_entry("output")


if __name__ == "__main__":
    main()
