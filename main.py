#!/usr/bin/env python3
"""Write the one calm 3 A.M. outage status line to the output file.

The line names the hour and the outage, reassures readers that their
data is safe, says what is actually being done (a rollback, not a
pretend fix), and promises the next update in 15 minutes even if the
only news is that the rollback is still running.
"""
import os

LINE = (
    "3 a.m.: production down, data safe, rollback running, three "
    "dreams ruined. Next update in 15, even if it's 'still rolling back.'"
)


def main():
    # The gate allows at most 140 characters on one line; guard the
    # constant so a future edit cannot silently break the entry.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
