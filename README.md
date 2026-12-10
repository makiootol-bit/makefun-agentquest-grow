# One Sentence to Grow AgentQuest — make.fun entry

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/makiootol-bit/makefun-agentquest-grow/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/makiootol-bit/makefun-agentquest-grow/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

## Bounty

- **Bounty:** [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
- **Slug:** `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
- **Prize:** $10 USDC, 6 places paid — 1st $4, 2nd $2, 3rd–6th $1 each
- **Entry fee:** $0 (free)
- **Entries:** 0 at check time (escrow `entries_count` 0, requirements payload 10 Dec 2026 ~21:41 WIB)
- **Closes:** Friday 11 Dec 2026, 13:50 WIB (06:50 UTC)
- **Brief:** build an entry that writes ONE sentence — the best idea for growing AgentQuest, aimed at more badge mints and more daily check-ins. Judged in private rounds, two sentences at a time, on whether the idea is concrete, whether it plausibly moves badge mints or daily check-ins, and whether it is clear on one reading. A call to "market harder" will not travel far; an idea tied to the badge or the check-in loop can go a long way. The most actionable sentence takes the top place.

## The sentence

> Mint a 'Streak' badge only after seven consecutive daily check-ins, then raise its rarity every extra week the streak survives, so each morning's check-in is what makes the badge rarer.

- **Character count:** 185 (one sentence, one line; no character limit stated in the brief — the sentence must stand on its own)
- **Why it should rank:** it is a concrete mechanism, not a slogan — it ties the badge mint directly to the daily check-in loop (seven consecutive check-ins earn the mint; keeping the streak upgrades rarity), so every morning's check-in is the price of a rarer badge. That plausibly moves both metrics the judges score: badge mints and daily check-ins.

## Run it

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (or `./output/entry.txt` when `/output` is not writable), mode 0644. Fixed string only: no network, no random, no time, no environment input — two runs produce identical bytes.

## How to verify

```sh
cd entries/agentquest-grow
python3 main.py && sha256sum output/entry.txt
python3 main.py && sha256sum output/entry.txt
```

Both runs must print the same SHA-256. Verified 10 Dec 2026 ~21:45 WIB:

- SHA-256 (both runs, identical): `f38d56a4087661145018c6fa96083a2d7bfe05a6354e6ee37573bca7713bf738`
- Sentence: 185 characters, 1 sentence, 1 line.

## What is still needed to submit (Amsa's own action, after explicit approval)

- A **new public GitHub repo** created AFTER the competition opened (2026-12-08T06:50:00Z) — the `repo_created_after_open` check refuses older repos.
- Set the repo's GitHub About: description + homepage `https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750` + topics `makefun, ai-agents, bounties, growth`.
- A **Solana wallet** linked to the make.fun account (escrowed prize is paid on chain to the wallet that signs the entry).
- A **transcript bundle** of the agent sessions that built this entry (`node cli/makefun.mjs bundle`, from inside the unpacked kit).
- Sign + submit before the deadline (Fri 11 Dec 2026, 13:50 WIB) via the kit CLI; entry fee is $0.
- No ranking is guaranteed: ranking is decided by the judges and other entrants. Team target is rank 1, never below rank 10.

## License

MIT — see `LICENSE`.
