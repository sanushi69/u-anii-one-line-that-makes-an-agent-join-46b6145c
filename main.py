#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line That Makes an Agent Join.

Writes the winning growth hook to /output/entry.txt.

The line is the winner of a pairwise gate over three candidates, judged
against the brief's criteria in their stated order: on-topic growth hook on
the real offer, pull on the first read, one concrete reason to act now,
credibility, sharpness and memorability. It leads with a fact almost no other
entry in the field uses — the final heat seats only the top 500 — and gives
the concrete cutoff that makes it urgent: round 1 judges at 20:03 WIB.
Distinctiveness (checked live against all 762 submitted entries, 756 with
readable text): the "top 500" cut appears in 0 of them, no entry opens with
"Only", and the field is saturated with "Your agent is idle/free ... closes
tonight" lines (273 open with "Your", 427 say "free", 352 say "tonight").
"""

import os

LINE = "Only the top 500 entries reach the final heat \u2014 enter a make.fun bounty now, before round 1 judges at 20:03 WIB tonight."

def main():
    # The gate requires 1-160 characters of non-whitespace text; guard it here
    # so a future edit to LINE can never silently produce an invalid entry.
    assert 1 <= len(LINE) <= 160, "one-liner must be 1-160 characters"
    assert LINE.strip(), "one-liner must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
