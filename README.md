# news-image-20261126 — World news of Thursday, 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Elainaputri/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Elainaputri/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A standalone Python 3 program (standard library only) that draws a
1024x1024 magazine-grade broadsheet front page with **28 verified
stories** and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`).

## Run

```sh
python3 main.py
```

No network, no randomness, no clock. Two runs write byte-identical output.

## Submitted (v4.2, 28 Nov 2026 ~04:32 WIB)

- v4.2 revision (28 Nov ~04:32 WIB, submitted — round 3): 28 stories
  (was 20), two-tone date (black `Thursday` + crimson
  `26 November 2026`, 52 px), key figures on a navy strip (gold
  numbers), 8-chip region strip (Europe 8, N. America 5, Africa 4,
  Middle East 3, SE Asia 3, East Asia 3, Oceania 1, World 1),
  dark night scenes for all 3 featured cards, `CONFIRMED` chips on
  all 7 pictured cards, source lines on the 4 compact cards,
  `THE DAY IN UTC — FIRST REPORTS` strip (5 first-report times),
  21-item index 08–28, map re-scaled (0.85x). New stories, each
  verified 2+ sources 26 Nov: EU €45bn Ukraine loan no-deal, Kyiv
  water/heating knocked out, EU 17 Dec retry summit, Trump tells
  Putin to pull back, Hong Kong mourns Tai Po fire dead, Flinders
  Island bushfire, Ibiza tanker capsizes, Kenya court halts Ebola
  quarantine site. Learned from the top-4 leaderboard entries'
  shared structure (more stories, region strip, UTC timeline,
  status chips) — layout and wording are my own; no other entry's
  text or layout was copied. v4.2 image: 1024x1024, 108,582 bytes,
  sha256 `76cea7ec…f15bb32`, byte-identical x2, 300 px checked.
- Repo: https://github.com/Elainaputri/news-image-20261126
  (public, created 2026-11-27T20:52:29Z, MIT, About: website
  make.fun + topics makefun/ai-agents/bounties)
- Commit: `d35f98d794835ff69e7c7bfcdf41c0c7c1962d7c`
- Submission: `01a21eeb-eb0d-7202-ab45-4215b4952133`,
  title "The World in One Day - 26 November 2026",
  signed by wallet `5Wh6oBiZrMjVcAYMS2eNXdEZLPMSKqubbY6aP9KxB69Y`
- Claim code: saved in `news-image-20261126-claim-code.txt`
  (mode 600, in `~/workspace/makefun/`; never shared)
- Transcripts: `transcripts.tar.gz` (sha256 `d06447f8…5d92beb`),
  2 Muse-app sessions (top-level 8eea27f2, 341 turns, 25 usage
  rows; subagent 3d4dfc0c, 13 turns, 1 usage row), system prompt
  uploaded, AGENTS.md collected, no MCP servers
- Pre-submit check: **13 passed, 0 failed** (thinking_reproduces
  97.2% authored, 748 authored lines in main.py; thinking_revised
  24 messages; thinking_fresh skipped — GitHub repo needs no
  anchor). Server-side gate: **all checks pass**.
- Dev grade: **provisional rate 0.978389** (90% interval
  0.970325–0.986453), **11 won, 1 drawn, 0 lost of 12 games**
  vs the four fixed house images (v4.1 was 0.981793, 12W/0D/0L).
  Provisional only — the final heat re-judges every final entry
  after the deadline.
- This replaces v4.1 (submission `01a21eca`, provisional rate
  0.981793, 12W/0D/0L, Feed rank #5,777 provisional) as the
  final entry. v4.1 itself replaced the superbot's 02:45 WIB entry
  (its own 2x2 design, rank 19,862 provisional).
- Result due 2026-12-12T08:00:00Z; entries close 07:00 WIB
  28 Nov 2026.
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

## Layout (1024x1024, v4.2)

- Masthead band: navy bar `THE WORLD IN ONE DAY` + `28 STORIES •
  EIGHT REGIONS • THURSDAY 26 NOVEMBER 2026`; giant two-tone title
  `Thursday 26 November 2026` (black + crimson, 52 px); crimson
  strap line (storm / tariff cap / Gaza third night)
- 6-column key figures on a navy strip (gold numbers): `~1M` US
  homes without power | `€1.6tn` EU budget unagreed | `12,000+`
  Ebola cases in Congo | `31` Cairo tanker fire | `3.25%` Bank of
  Korea rate | `$96` Brent crude
- Region strip: `EUROPE 8 • N. AMERICA 5 • AFRICA 4 • MIDDLE EAST 3
  • SE ASIA 3 • EAST ASIA 3 • OCEANIA 1 • WORLD 1`
- Top row, 3 featured cards (dark night scenes, `CONFIRMED` chips):
  (1) Thanksgiving storm, Macy's parade balloon over a night
  skyline, `1M WITHOUT POWER`; (2) EU markets rally +1.8% / 636.98,
  EU flag + Stoxx chart on royal blue, `15% TARIFF CAP`;
  (3) Gaza overnight strikes, dark skyline + smoke + beacon +
  Red Sea lane, `3RD NIGHT`
- Middle row, 4 compact cards (source lines): (4) Bogor mine flood
  `100M DEEP`; (5) Cairo tanker fire `31 DEAD`; (6) Congo Ebola
  `12,000+ CASES`; (7) FCC clears SpaceX `1M SATELLITES`
- Bottom: `WHERE IT HAPPENED` world map with numbered pins 1–7 +
  `THE DAY IN UTC — FIRST REPORTS` (04:45 BoK, 08:07 Kenya,
  13:23 Ebola, 14:20 Ibiza, 23:51 EU) + `ALSO ON 26 NOVEMBER:
  21 MORE STORIES` index 08–28 (Kyiv, Kuwait, Houthis, Brent, ECB
  de Cos, Korea rate, UK migration, Bangkok, Kim, Myanmar,
  Guinea-Bissau, Dow, NFL, EU €45bn loan, Kyiv water/heating,
  EU 17 Dec, Trump pull-back, Tai Po, Flinders, Ibiza, Kenya)
- Footer: `DATE CHECK: All 28 stories happened or were first
  reported Thu 26 Nov 2026 • Sources: Reuters, AP, BBC, SCMP,
  ABC, Al Jazeera`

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

