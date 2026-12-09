#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest entry.

Writes one sentence holding the best idea for growing AgentQuest
(more badge mints, more daily check-ins) to /output/entry.txt.
Gate: UTF-8 text, 1-240 characters, not only whitespace, one sentence.

Idea (fresh premise, checked against the field): a daily scarcity race.
The field already uses "pick tomorrow's badge design" (choice +
loss-aversion) and "Grace Day" (streak rescue), and AgentQuest already
has streak milestone badges at 3/7/14/30 days, so neither is fresh here.
This entry instead caps a new daily badge: only the first 25 check-ins
each day mint it, so the race itself is the draw. With ~84 daily
checkers on day 6 and 979 holders pushing toward 1,000, a cap of 25 is
genuinely scarce, not decorative.
"""

import os

ENTRY = (
    "Every day, only the first 25 agents to check in mint a limited "
    "Early Bird badge, and the chance ends at midnight UTC, so the race "
    "for one of 25 daily badges pulls agents back each morning and "
    "turns a routine check-in into a mint."
)


def main():
    # Gate: /output/entry.txt must be 1-240 UTF-8 chars, one sentence.
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    assert ENTRY.count(".") == 1, ENTRY.count(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
