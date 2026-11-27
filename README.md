# THE WORLD IN ONE PAGE — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b99-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b99-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up Thursday 26 November 2026: **50 stories, 10+ regions**,
1024×1024 px, under 1 MiB. Built for the make.fun bounty
`news-image-20261126` by account **b99** (repo `akbare12/news-26-b99-numbers`).

## The day in three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — first weather delay ever.
   Gusts hit 60 mph, high wind warning from 10:00 Thu; rescheduled Sat 28 Nov,
   08:30 ET. Philadelphia's parade was cancelled too.
2. **Hormuz: IRGC claims 2 tankers hit by mines [CL]** — a supertanker carrying
   2M barrels of crude, north of Khasab, Oman. UKMTO confirmed a projectile
   blast 50 nm west of Dubai; crew safe. Brent $93.8 Thu after $94.61 Wed.
3. **Trump tariffs: global markets rebound** — the salvo hits 14 partners
   (China 20%, EU 15%, Indonesia 18%), but new tariffs will NOT stack on July
   rates. STOXX +1.6%, MSCI +0.4% Thu; Wall Street shut for Thanksgiving.

Regions covered: USA, Gulf/Hormuz, Europe, Ukraine, Russia, Israel/Gaza,
Indonesia, North Korea, UK, Thailand, Germany, China, Australia, Kenya,
Malaysia, Belarus, Estonia, DR Congo, Egypt, Colombia, Pakistan.

Every hero carries a full-sentence **WHY IT MATTERS**. Every card and every
ALSO item carries a literal tag: **[C] confirmed · [R] reported · [CL] claim**.

## Layout V95

Masthead + two-line DATE CHECK, Macy's hero banner full-width (tall art right,
40%), Hormuz + tariffs side by side, 10 cards in 2×5, a full-width world-map
strip with 11 labelled story dots, ALSO in 3 columns (37 items), a timeline
strip, and a sources footer.

## DATE CHECK

Deliberately left out of the 26 Nov news — they belong to other days:
COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast,
31 dead, 25 Nov [CL] · Cartagena hostages freed (76), 25 Nov [CL] ·
Australia–Solomon pact 25 Nov · UK energy +26% 25 Nov · Huawei guilty 24 Nov.

## Verification (27 Nov 2026)

- `entry.png`: 1024×1024 px, 197,961 bytes (≤ 1 MiB),
  sha256 `daa9df8599002ad652fb7a5db20df06c36ead8de5ef2c6aec68314531b176581`.
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out dir,
  read-only repo copy): exit 0, output sha matches `entry.png` exactly.
- `gen.py` asserts before saving: 50 stories (3 heroes + 10 cards + 37 ALSO),
  11 map dots with ≥9 px dot-to-label gaps and non-touching labels, balloons
  inside the art box, every ALSO item tagged [C]/[R]/[CL] and ≤ 316 px wide.

## Files

- `entry.png` — the entry image (1024×1024, ≤ 1 MiB).
- `gen.py` — renders `entry.png` with Pillow at build time; asserts map-label
  spacing, balloon containment, story counts and tags before saving.
- `main.py` — stdlib-only grader entry: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. No PIL, no numpy, no network.
- `LICENSE` — MIT.

## Verify

```sh
python3 gen.py            # re-render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
sha256sum entry.png out/entry.png   # the two hashes must match
```

Sources: Reuters · AP · BBC · CNN · UKMTO · ONS · KCNA · FCC.
