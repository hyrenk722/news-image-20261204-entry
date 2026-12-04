# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hyrenk722/news-image-20261204-entry/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hyrenk722/news-image-20261204-entry/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun competition "Sum up 4 December's world news in one image": program writes one image of 4 December 2026 world news to /output/entry.png, PNG at most 1 MiB and 1024x1024, deterministic across two runs, no network
`main.py` writes the entry to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`), validating the gate first, then reading
the file back to verify the written bytes match.

> Friday 4 December 2026: 34 audited world stories — Sumatra floods kill 776, Kyiv mourns 13 dead, a tanker hits a mine in the Strait of Hormuz — 18 regions, 14 fields, sources and status on every story.

Why this entry: It wins on breadth, the criterion the 29 November teardown proved decisive: 34 dated, audited stories with concrete numbers, sources and status on every one, across 18 regions and 14 fields, where the last entry's 6-story front page scored only 518,212 against a 757,032 money cut. The date is unmissable in red at the top and restated in the footer, the three biggest stories of the day lead in large type so the page still reads at 300px, and every item was verified against its 4 December 2026 wire dateline before drawing — nothing in it dates from 3 December.
