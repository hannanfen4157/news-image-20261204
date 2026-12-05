[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hannanfen4157/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hannanfen4157/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Image — Friday 4 December 2026

A make.fun entry for the [news-image-20261204](https://make.fun/bounty/news-image-20261204) bounty.
`main.py` copies the repository's own `entry.png` — the newspaper front
page that sums up the world's news of Friday 4 December 2026 — to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

## The six stories

The image is a front page headed **FRIDAY 4 DECEMBER 2026** (the judge is
not told the day, so the date is the biggest thing on the page), with six
panels, each naming its source:

1. **Russia — Blast kills five at Russia's top nuclear arms lab.**
   An explosion at the Federal Nuclear Centre in Sarov killed five staff;
   officials say no radiation leaked and the public is safe. (AP)
2. **United States — US jobs go into reverse: 6,000 lost in November.**
   The economy unexpectedly shed 6,000 jobs in November; unemployment
   dipped to 4.0% before the Fed meets. (BBC)
3. **Gaza — 500-strong force set for Gaza within 60 days.** About 500
   troops — from Kosovo, Morocco, Albania, Egypt and Jordan — could deploy
   within 60 days, starting in Rafah. (AP / Al Jazeera)
4. **Technology — Nvidia misses SEC deadline amid Huang probe.** Nvidia
   missed its quarterly filing deadline amid a probe of CEO Jensen Huang's
   affairs, a day after he told the Senate its chips were smuggled into
   China. (Dow Jones)
5. **South Korea — Yoon's jail term cut from 30 years to 23.** An appeals
   court cut former president Yoon Suk-yeol's sentence for ordering drone
   flights into North Korea, from 30 years to 23. (Yonhap)
6. **Philippines — Duterte takes the stand at impeachment trial.** Vice
   President Sara Duterte testified for the first time at her Senate
   impeachment trial, facing charges over unexplained wealth. (AP)

All six stories were reported on Friday 4 December 2026 and were
cross-checked against at least two independent news round-ups of that day
(AP headlines, Just Security's Early Edition, Journal of Occurrences'
World Brief, Open Chronicle's Global News Brief).

## How it runs

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` uses only the Python standard library (`os`, `shutil`, `struct`,
`sys`, `hashlib`) — no network, no third-party packages — and copies the
repo's own `entry.png` (1024×1024, under 1 MiB) to the output directory,
verifying the PNG magic, the IHDR dimensions and the size, and that the
copy is byte-identical to the source. Running it twice writes identical
bytes.

## License

MIT — see `LICENSE`.
