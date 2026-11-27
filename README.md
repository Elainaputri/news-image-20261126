# news-image-20261126 — World news of Thursday, 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Elainaputri/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Elainaputri/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A standalone Python 3 program (standard library only) that draws a
1024x1024 magazine-grade broadsheet front page with **20 verified
stories** and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`).

## Run

```sh
python3 main.py
```

No network, no randomness, no clock. Two runs write byte-identical output.

## Verified (v4.1 font fix, 28 Nov 2026 ~03:32 WIB, Card 2 patch ~03:40 WIB)

- `1024 x 1024` PNG, 89,358 bytes (limit 1 MiB)
- Two runs: identical sha256
  `75939182f1c38f82fd8da2732dea8dcd5a1c40ea0552823d1e60bbfb2896ee66`
- Default `/output/entry.png` run produces the same hash
- Runtime ~2 s, `python3 -m py_compile main.py` clean
- 300x300 downscale checked visually: masthead, key figures, card
  headlines and map/index structure stay readable; zero text overlap
- Card 2 patch: `+1.8%` and `636.98` shifted 20 px left (were
  overlapping badge 2 by 9.2 px); now 17.6 px between the labels
  and 10.8 px clear to badge 2, verified numerically and with a
  zoomed crop of the card's top-right corner.
- Font-legibility fix (v4.1): every glyph's advance is now
  `>= max_x + 1` and every bowl touches its stem (`b`, `d`, `g`,
  `p`, `q` redesigned — "Thursday"/"November"/"gold-mine"/
  "outbreak" no longer misread); `~` glyph added (`~1M` renders
  fully); explicit tracking 1.5 px (3 px in the 2048 buffer) plus a
  stroke-aware extra gap that guarantees every adjacent pair of
  strokes keeps >= 0.5 px clear space (verified programmatically
  over every drawn string); bold 0.15 / regular 0.105, headlines
  17 px / 16 px at weight 0.15–0.17; line heights descender-safe
  (featured 26 px, compact 24 px, index 18 px, rows 35 px); all 7
  headlines wrap to exactly 3 lines, all 13 index items to <= 2.
  Two key-figure labels shortened to fit their columns
  ("Ebola cases in Congo", "Cairo tanker fire"). Pass-D
  intermediate backed up as `research/entry-v4d-pass.png`.
- v4 replaces v3.1 (backed up as `research/main-v3.1.py` +
  `research/entry-v3.1.png`): new engine — 2048x2048 supersampled
  render with scanline polygon fills + Wu anti-aliased lines +
  box-downsample, and a from-scratch proportional vector typeface
  (single-stroke, KX=0.68 condensed). Pass-2 fixes: font width,
  stroke weight, Earth clipped to its card, masthead/banner spacing,
  EU flag and +1.8%/636.98 separation.
- EU budget figure re-verified 28 Nov (Reuters + EUobserver, saved
  in `research/you-eu-budget.json`): €1.58tn budget, leaders left
  Brussels with no deal on 26 Nov.

## Research — you.com API + hype ranking

10 paid you.com API searches (`--server main --auth`, `you-search`,
freshness `2026-11-26to2026-11-27`) across 6 beats returned 200 results
/ 179 distinct URLs, saved in `research/you-q*.json`. Cost about $0.25
(balance $99.94 → $99.69). Hype = distinct outlets covering each story:
storm (20+ outlets) > tariffs/markets (full beat) > Mideast (AP
syndicated ~10x) > SpaceX (~10) > Ebola (AP + syndication). The 4
stories on this page are the top-hype items with geographic diversity
(Europe, North America, Middle East, Asia); the other 16 verified
stories (Cairo, Kyiv, Kuwait, Houthis, Brent, ECB, Korea, UK migration,
Bangkok, SpaceX, Ebola, Kim, Myanmar, Guinea-Bissau, Dow, NFL) were
in v2's 20-story grid, backed up in `research/main-v2-20stories.py`.

## Layout (1024x1024)

- Masthead band: navy bar `THE WORLD IN ONE DAY` + `20 STORIES •
  NINE REGIONS • THURSDAY 26 NOVEMBER 2026`; giant title
  `Thursday 26 November 2026`; crimson strap line (storm / tariff
  cap / Gaza third night)
- 6-column key figures: `~1M` US homes without power | `€1.6tn`
  EU budget unagreed | `12,000+` Ebola cases in Congo | `31`
  Cairo tanker fire | `3.25%` Bank of Korea rate | `$96`
  Brent crude
- Top row, 3 featured cards: (1) Thanksgiving storm, Macy's parade
  balloon over skyline, `1M WITHOUT POWER`; (2) EU markets rally
  +1.8% / 636.98, EU flag + Stoxx chart, `15% TARIFF CAP`;
  (3) Gaza overnight strikes, skyline + smoke + beacon + Red Sea
  lane, `3RD NIGHT`
- Middle row, 4 compact cards: (4) Bogor mine flood `100M DEEP`;
  (5) Cairo tanker fire `31 DEAD`; (6) Congo Ebola `12,000+ CASES`;
  (7) SpaceX 1M satellites `1M SATELLITES`
- Bottom: `WHERE IT HAPPENED` world map with numbered pins 1–7 +
  `ALSO ON 26 NOVEMBER: MORE STORIES` index 08–20 (Kyiv, Kuwait,
  Houthis, Brent, ECB de Cos, Korea rate, UK migration, Bangkok,
  Kim, Myanmar, Guinea-Bissau, Dow, NFL)
- Footer: `DATE CHECK: Every story happened or was first reported
  on Thursday 26 November 2026 • Sources: Reuters, AP, BBC,
  Barron's, The Times`

## How it works

`main.py` renders at 2048x2048 (supersampled 2x) with a hand-built
Canvas: scanline polygon fills, Wu anti-aliased lines, thick-line
quads, discs/rings, and a from-scratch proportional vector typeface
(single-stroke glyphs, condensed KX=0.68). The buffer is box-filter
downsampled 2x2 to 1024x1024 and encoded as PNG with `zlib` +
`struct` only. No PIL, no external assets, no downloads.

## Sources

See `SOURCES.md` — every fact verified against at least two reports
dated 26 November 2026, with date notes for stories whose underlying
incident was a day earlier (tariff proposal, Cairo crash, Bogor flood)
and a list of checked-but-excluded items.

