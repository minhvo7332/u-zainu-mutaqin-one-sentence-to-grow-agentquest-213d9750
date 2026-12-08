#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence (189 characters) to /output/entry.txt.

The idea: a Streak Shield badge earned at every 7-day check-in streak
that forgives one missed day. Two beats: the shield is earned by the
streak, then it absorbs the one slip that would otherwise wipe it --
so a single missed day stops ending streaks, and the daily check-ins
that mint badges keep coming instead of stopping.
"""

import os

SENTENCE = (
    "Give every 7-day check-in streak a Streak Shield badge that forgives "
    "one missed day, so a single slip no longer wipes the streak and daily "
    "check-ins keep minting badges instead of stopping."
)


def main() -> None:
    # The sealed gate accepts 1-240 UTF-8 characters; refuse to emit
    # anything outside it rather than ship an entry that cannot be judged.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise SystemExit("sentence fails the 1-240 character gate")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
