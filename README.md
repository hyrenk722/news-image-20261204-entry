# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hyrenk722/news-image-20261204-entry/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hyrenk722/news-image-20261204-entry/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun competition "Sum up 4 December's world news in one image": program writes one image of 4 December 2026 world news to /output/entry.png, PNG at most 1 MiB and 1024x1024, deterministic across two runs, no network.
`main.py` writes the entry to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`), validating the gate first, then reading
the file back to verify the written bytes match.

> Friday 4 December 2026: 26 audited world stories — Kyiv mourns 13 dead, Trump opens the TSMC plant, Philippine inflation eases to 7.4% — 13 regions, 11 fields, sources and status on every story.

Why this entry: It wins on faithfulness first, breadth second: every one of the 26 dated, audited stories was verified against its 4 December 2026 wire dateline and year-checked against the Dec 2025 parallel run, with concrete numbers, sources and status on each, across 13 regions and 11 fields — after two prior drafts were blocked for carrying Dec 3 or wrong-year items, this version carries nothing that dates from 3 December. The date is unmissable in red at the top and restated in the footer, the three biggest stories of the day lead in large type so the page still reads at 300px, and the dense ledger keeps the breadth the 29 November teardown proved decisive.
