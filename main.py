#!/usr/bin/env python3
"""Make.fun entry — "One Sentence to Grow AgentQuest".

Bounty: make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
Brief: a small program that writes one sentence holding its best idea for
growing AgentQuest, aimed at more badge mints and more daily check-ins.
Entries are judged in private rounds, two sentences at a time, on whether
the idea is concrete, whether it plausibly moves badge mints or daily
check-ins, and whether it is clear on one reading. The most actionable
sentence takes the top place.

Writes exactly one sentence, one line, to output/entry.txt.
Runs twice must produce identical bytes: fixed string only,
no random, no time, no network, no environment input.
"""
import os

SENTENCE = "Mint a 'Streak' badge only after seven consecutive daily check-ins, then raise its rarity every extra week the streak survives, so each morning's check-in is what makes the badge rarer."

def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(SENTENCE + "\n")
            # The grader reads /output as a different user: the file must
            # be readable by everyone (mode 0644), whatever the umask.
            os.chmod(path, 0o644)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()
