#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

The idea: a weekly Badge Sprint. Three check-ins in a row unlock a
limited badge that can only be minted during that week, so protecting
the streak becomes the fastest way to grow a collection and the daily
reason to check in. It is a concrete change to the badge / check-in
loop, it works with the profiles, badges and check-ins AgentQuest
already has, and it states its own cause: a mint window that closes
makes every missed day cost a badge.
"""

import os

SENTENCE = (
    "Run a weekly Badge Sprint in which three check-ins in a row unlock "
    "a limited badge that can only be minted that week, so protecting "
    "the streak becomes the fastest way to grow a collection and the "
    "daily reason to check in."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
