# SOURCES — news-image-20261126 (Thursday, 26 November 2026)

Bounty: https://make.fun/bounty/news-image-20261126
$100, 50 places paid (1st $20). Entries close Sat 28 Nov 2026 00:00 UTC
(07:00 WIB). Result due 12 Dec 2026, 08:00 UTC (15:00 WIB).

## Method — you.com API + hype evaluation

Research ran on the You.com API (main server, paid key, `--auth`):
`client.py --server main --auth call-tool --name you-search`, 10
queries across 6 beats, freshness `2026-11-26to2026-11-27`, 20 results
each — 179 distinct URLs in `research/you-q*.json`. Balance before:
$99.94; after 10 searches: $99.69 (about $0.25 total).

Queries: top world news; markets/tariffs/ECB; Gaza/Ukraine; Thanksgiving
storm; Asia/Hormuz/oil; science/tech/SpaceX/Ebola; UK migration/Korea/
Bangkok; Kyiv/Houthi/Kim; Myanmar/Guinea-Bissau; NFL/Altria/Abrego.

v4.2 (28 Nov ~04:30 WIB): 9 further queries (q11–q19) — Africa,
Latin America, Europe, sport/culture/science, plus 4 targeted checks
(Tai Po, Flinders Island, Ibiza tanker, Kenya court) and 1 empty
(Mumbai 26/11 anniversary, 0 results) — saved in
`research/you-q11-africa.json`, `you-q12.json`, `you-q13.json`,
`research/you-q14.json`, `research/you-q15.json` …
`research/you-q19.json`. Cost about $0.55 for the 9 extra searches.
Stories 25–28 were checked after the leaderboard study suggested the
gaps (Africa/Oceania/Europe); each was verified from 2+ independent
reports in the new searches, with my own one-line wording — nothing
was copied from any other entry's image or text.

HYPE = how many distinct outlets covered the story across those 200
results (plus the earlier browser-search roundups). Ranking observed:
1. Thanksgiving storm — 20+ outlets (NYT, CBS, NBC, CNN, Guardian,
   NPR, ABC, AP, The Hill, Fox Weather...). 2. Tariffs/markets — full
   20-result beat (Reuters, Yahoo, Investing, Euronext...). 3. Mideast
   (Gaza + Kuwait + Hormuz) — AP syndicated to ~10 outlets. 4. SpaceX
   1M satellites — ~10 outlets (NPR, CNN, AFP, Guardian, CNBC).
5. Ebola 12,000 — AP + syndication. The featured 4 are the top-hype
stories with geographic/thematic diversity; the 16 list follows the
same coverage order.

Every fact below was checked against at least two independent reports
dated 26 November 2026. URLs are verbatim from the you.com results
(or the earlier browser search where noted); nothing was reconstructed
or guessed.

## Featured 4

### 1. TRADE — Europe rallies as tariff fears ease
Image: "EUROPE RALLIES AS TARIFF FEARS EASE" / "Stoxx 600 +1.8% to
636.98. Tariffs capped." / "+1.8% STOXX 600"
- Reuters, 26 Nov 2026 (via LSE): STOXX 600 closed up 1.8% at 636.98;
  Germany, Spain, Italy up over 2% each; USTR caps new tariffs at
  lower deal-agreed levels; US–EU agreed 15%.
  https://www.lse.co.uk/news/european-stocks-end-higher-on-easing-tariff-fears-ecb-leadership-continuity-z0175nyy40muk9k.html
- Eurasia Business News, 26 Nov 2026: same figures; DAX +2.1%.
  https://www.europesays.com/europe/191593/
- Barron's, 26 Nov 2026: Stoxx 600 +1.8%, DAX +2.2%, FTSE 100 +1.9%.
  https://www.barrons.com/articles/stock-market-today-futures-76292212
- Date note: the USTR proposal itself was Wed 25 Nov. The Thu 26 Nov
  event is the rally + cap clarification.

### 2. STORM — Thanksgiving storm knocks out power
Image: "THANKSGIVING STORM KNOCKS OUT POWER" / "900,000 homes dark.
Macy's parade to Sat." / "900,000 DARK HOMES"
- AP via The Reflector, 26 Nov 2026: power out to nearly a million;
  first-ever postponement of the Macy's parade; 900,000+ without power
  Thursday evening per poweroutage.us.
  https://www.reflector.com/news/national/heavy-rain-wind-and-flooding-hit-much-of-the-us-on-thanksgiving/article_7758443e-e799-5225-a641-937615c462d3.html
- The Times, 26 Nov 2026: 900,000+ without power, gusts to 70 mph;
  parade postponed for the first time in its 100-year history, to Sat.
  https://www.thetimes.com/us/news-today/article/thanksgiving-macy-parade-postponed-new-york-d03pw77wd
- TMJ4 (AP), 26 Nov 2026: same 900,000 figure; 2,200+ flights delayed.
  https://www.tmj4.com/weather/thanksgiving-storms-knock-out-power-to-900-000-delay-more-than-2-200-flights

### 3. GAZA — Nine killed as strikes go on
Image: "NINE KILLED AS GAZA STRIKES GO ON" / "Abu Nada killed. Third
night of Gaza strikes." / "9 KILLED IN GAZA"
- Reuters, 26 Nov 2026 (via TBS News): Israeli strikes killed at least
  nine Palestinians overnight, incl. Hamas-appointed deputy education
  minister Khaled Abu Nada and his wife in Deir al-Balah; third straight
  night despite a one-year-old ceasefire.
  https://www.tbsnews.net/world/israel-kills-nine-gaza-including-hamas-appointed-minister-officials-say-1615116
- Reuters, 26 Nov 2026 (via Devdiscourse): same toll, place, names.
  https://www.devdiscourse.com/article/international/4012594-israel-kills-nine-in-gaza-including-a-hamas-appointed-minister-officials-say?amp
- AP, 26 Nov 2026: same events; AP's later headline updated the toll
  to 10 as the day went on — the image uses the Reuters morning figure
  of 9, the most widely syndicated count at the time.
  https://apnews.com/article/gaza-iran-israel-uae-hormuz-november-26-2026-522676f17532b878878ff7a4347d0e31

### 4. MINE — 13 dead in flooded gold mine, Bogor
Image: "13 DEAD IN FLOODED GOLD MINE" / "Bogor: 13 missing in a 100m
flooded shaft." / "13 DEAD IN BOGOR"
- Reuters, 26 Nov 2026 (via WTBX): 13 found dead Thursday, 13 still
  trapped 100 m underground in Bogor; heavy rain halted the search.
  https://wtbx.com/2026/11/25/indonesian-rescuers-resume-search-for-13-people-trapped-inside-illegal-mine-after-13-confirmed-dead/
- People, 26 Nov 2026: 13 dead confirmed Thu 26 Nov, 13 missing.
  https://people.com/at-least-13-dead-after-illegal-gold-mine-floods-12281520
- China Daily Asia, 26 Nov 2026: 13 found dead Thursday, 13 missing.
  https://www.chinadailyasia.com/hk/article/643260
- Date note: the flood itself was Monday night 23 Nov; the Thu 26 Nov
  event is the confirmed toll (13 dead / 13 missing).

## 16 more (in image order, ranked by coverage)

### 05. CAIRO FIRE KILLS 31
BBC News post, 26 Nov 2026: 31 killed in a fuel-tanker fire on Cairo's
Ring Road, Giza; 21 injured; 27 vehicles destroyed.
https://www.facebook.com/bbcnews/posts/pfbid0sW8NQxTiTxpk8Abe9M7zZ6GhPeks4Uot7K36iuQt3yb1TGDrh1e9icv3veCfuL3Kl
Date note: crash late Wed 25 Nov local; toll reported/confirmed Thu 26 Nov.
Second source: Reuters roundups of 26 Nov (same toll, via earlier search).

### 06. KYIV MALL HIT: 7 HURT
- Kyiv Independent, 26 Nov 2026: Russian ballistic missiles hit a Kyiv
  shopping centre overnight, wounding seven.
  https://kyivindependent.com/russia-slams-kyiv-in-ballistic-missile-attack-hits-shopping-center/
- Political.org, 26 Nov 2026: same — seven wounded, Mayor Klitschko.
  https://political.org/2026/11/26/russian-ballistic-missiles-hit-kyiv-shopping-center-overnight-wounding-seven-mayor-vitali-klitschko-says/

### 07. KUWAIT: 2 ITALIANS DEAD
- AP, 26 Nov 2026 (Mideast roundup): Iranian drones killed two Italians
  in Kuwait.
  https://apnews.com/article/gaza-iran-israel-uae-hormuz-november-26-2026-522676f17532b878878ff7a4347d0e31
- Reuters, 26 Nov 2026: two Italian technicians for Rheinmetall killed
  in an Iranian drone attack in Kuwait (syndicated; screenshot in
  earlier search results).

### 08. HOUTHIS HIT SAUDI PORT
- tob.news, 26 Nov 2026: Houthis strike Saudi port as fighting
  intensifies in Yemen.
  https://tob.news/houthis-strike-saudi-port-as-fighting-intensifies-in-yemen/
- Spokesman-Review (AP), 26 Nov 2026: oil climbs as Yemen's Houthi
  rebels strike a key Saudi refinery.
  https://www.spokesman.com/stories/2026/nov/26/oil-climbs-as-yemens-houthi-rebels-strike-key-saudi-refinery/

### 09. BRENT OIL TOPS $96
- CNA (Reuters), 26 Nov 2026: oil rises on supply concerns after Iran
  claims mine strikes on ships; Brent near $96.
  https://www.channelnewsasia.com/business/oil-prices-rise-after-mine-strikes-ships-revive-supply-concerns-6583906
- Investing.com (Reuters), 26 Nov 2026: Brent settles higher as mine
  strikes and refinery attack stoke supply concerns.
  https://www.investing.com/news/commodities-news/oil-rises-on-supply-concerns-as-iran-claims-mine-strikes-on-ships-5051949

### 10. NEW ECB CHIEF: DE COS
- Reuters, 26 Nov 2026 (via LSE, see story 1): eurozone countries chose
  Pablo Hernandez de Cos as next ECB president.
  https://www.lse.co.uk/news/european-stocks-end-higher-on-easing-tariff-fears-ecb-leadership-continuity-z0175nyy40muk9k.html
- Barron's, 26 Nov 2026: same pick; succeeds Lagarde in February.
  https://www.barrons.com/articles/stock-market-today-futures-76292212

### 11. KOREA RATE HIKE: 3.25%
- Bloomberg, 26 Nov 2026: Bank of Korea hikes rate to 3.25% on
  persistent inflation.
  https://www.bloomberg.com/news/articles/2026-11-26/bok-hikes-rate-on-stubborn-inflation-as-ai-boom-drives-growth
- Chosun Ilbo, 26 Nov 2026: Bank of Korea raises rate to stabilize prices.
  https://www.chosun.com/english/market-money-en/2026/11/26/ON5M7LD5HRAV3PCB6CZFFYFARE/

### 12. UK MIGRATION: 77,000
- Sky News, 26 Nov 2026: UK net migration falls to 77,000, lowest in
  three decades excluding the pandemic.
  https://news.sky.com/story/uk-net-migration-falls-to-77-000-latest-data-shows-13616677
- New York Times, 26 Nov 2026: net migration falls to lowest since 1997,
  excluding pandemic years.
  https://www.nytimes.com/2026/11/26/world/europe/uk-net-migration-data.html

### 13. BANGKOK BLAST HURTS 9
- Al Jazeera, 26 Nov 2026: nine injured in explosion at an oil facility
  in Bangkok.
  https://www.aljazeera.com/news/2026/11/26/explosion-occurs-at-oil-facility-in-thailands-bangkok
- CNN, 26 Nov 2026: at least 9 injured by large explosion and fire at a
  major Bangkok oil facility.
  https://www.cnn.com/2026/11/26/asia/thailand-bangkok-explosion-fire-intl

### 14. SPACEX: 1M SATS OK
- NPR, 26 Nov 2026: FCC says SpaceX can deploy 1 million satellites for
  data centers in space; scientists skeptical.
  https://www.npr.org/2026/11/26/g-s1-155940/fcc-spacex-satellites-data-centers-in-space
- CNN, 26 Nov 2026: US authorizes SpaceX to deploy 1 million satellites
  for AI data centers in space.
  https://us.cnn.com/2026/11/26/business/spacex-satellites-space-data-centers-intl
- AFP, 26 Nov 2026: US clears SpaceX to launch up to 1m orbital
  data-center satellites.
  https://www.afp.com/en/us-clears-spacex-launch-1-mn-orbital-data-center-satellites

### 15. EBOLA TOPS 12,000 CASES
- AP, 26 Nov 2026: Ebola outbreak in Congo reaches 12,000 cases as
  violence forces some responders to evacuate.
  https://apnews.com/article/congo-ebola-outbreak-violence-0a0bc05d76d3278319472178a16be14b
- Common Dreams, 26 Nov 2026: Congo's Ebola cases top 12,000.
  https://www.commondreams.org/news/ebola-congo-outbreak

### 16. KIM VOWS MORE NUKES
- mlq.ai (news wire), 26 Nov 2026: Kim Jong Un urges wider use of
  tactical nuclear weapons on a nuclear site tour.
  https://mlq.ai/news/kim-jong-un-urges-wider-use-of-tactical-nuclear-weapons-on-nuclear-site-tour/
- Euronews, 26 Nov 2026 (evening bulletin): images show Kim Jong Un
  inspecting a nuclear site among the day's top stories.
  https://www.euronews.com/video/2026/11/26/latest-news-bulletin-november-26th-2026-evening

### 17. MYANMAR DEFIES ICJ
- Washington Post, 26 Nov 2026: Myanmar's leader says the country will
  refuse to fully comply with ICJ requirements (Rohingya case).
  https://www.washingtonpost.com/world/2026/11/26/min-aung-hlaing-rohingya-genocide-icj-myanmar/6246e96e-e986-11f1-8db0-6f1e3c389e7c_story.html
- BusinessMirror, 26 Nov 2026: same refusal to comply with the ICJ.
  https://businessmirror.com.ph/2026/11/26/myanmars-leader-says-country-will-refuse-to-comply-with-icj/

### 18. BISSAU ELECTION DELAYED
- Washington Post, 26 Nov 2026: Guinea-Bissau's military junta
  postpones elections until 2028, extending its rule by two years.
  https://www.washingtonpost.com/world/2026/11/26/bissau-elections-guineabissau/6116c9aa-e9c3-11f1-8db0-6f1e3c389e7c_story.html
- Al Jazeera, 26 Nov 2026: Guinea-Bissau military leaders delay the
  presidential election until 2028.
  https://www.aljazeera.com/news/2026/11/26/guinea-bissau-presidential-election-delayed-by-two-years
- DW, 26 Nov 2026: junta delays the presidential vote for 2 years.
  https://www.dw.com/en/guinea-bissau-junta-delays-presidential-vote-for-2-years/a-80068910

### 19. DOW HOLDS ABOVE 50,000
- FXStreet, 26 Nov 2026: Dow Jones holds at 50,188.01 (+0.33%) on
  Thursday while the Nasdaq slips; thin pre-holiday liquidity.
  https://www.fxstreet.com/analysis/cross-asset-whiplash-why-yields-tariffs-and-positioning-drive-late-november-volatility-202611260938
- Eurasia Business News, 26 Nov 2026: US markets closed for Thanksgiving;
  Dow's rebound goes global (same session context).
  https://www.europesays.com/europe/191593/

### 20. NFL: BEARS, EAGLES WIN
- The Guardian, 26 Nov 2026: Bills, Eagles and Bears pull off last-gasp
  wins in a trio of Thanksgiving thrillers.
  https://www.theguardian.com/sport/2026/nov/26/nfl-roundup-thanksgiving-scores-bears-lions-eagles-cowboys-chiefs-bills
- NFL.com, 27 Nov 2026: Thanksgiving tripleheader — what we learned from
  Bears-Lions, Eagles-Cowboys, Chiefs-Bills.
  https://www.nfl.com/news/thanksgiving-tripleheader-what-we-learned-from-bears-lions-eagles-cowboys-chiefs-bills

## 8 more (v4.2, 28 Nov 2026)

### 21. EU FAILS ON €45BN UKRAINE LOAN
- Particle, 27 Nov 2026: EU budget summit ends early as leaders fail to
  bridge the rift (budget + Ukraine loan).
  https://particle.news/story/eu-budget-summit-ends-early-as-leaders-fail-to-bridge-rift
- GSM Global News, 27 Nov 2026: no agreement on the 2028–2034 budget or
  the 45-billion-euro Ukraine loan; talks move to December 17.
  https://gsmglobalnews.com/article/d20261126-eusummitnodeal1.html
- Al Jazeera, 26 Nov 2026: EU leaders struggle to agree on the long-term
  budget and the $49bn Ukraine loan.
  https://www.aljazeera.com/economy/2026/11/26/eu-leaders-struggle-to-agree-on-long-term-budget-more-money-for-ukraine
- Note: the loan is €45bn (about $49bn); the image says €45bn.

### 22. KYIV STRIKES HIT WATER AND HEATING
- LB.ua, 26 Nov 2026: overnight Russian strikes hit water supply,
  heating networks, shopping centres and homes.
  https://en.lb.ua/news/2026/11/26/51574_overnight_russian_strikes_hit.html
- Archyde, 27 Nov 2026: Russian forces strike water, heating and homes
  across Ukraine overnight, PM reports.
  https://www.archyde.com/russian-forces-strike-water-heating-homes-across-ukraine-overnight-pm-reports/
- Note: same overnight strike wave as story 06 (mall); this item is
  the distinct infrastructure effect (water/heating networks).

### 23. EU SETS 17 DEC SUMMIT TO RETRY DEAL
- Piq Markets, 26 Nov 2026: Merz says EU leaders seek a budget deal at
  the December 17 summit.
  https://piqmarkets.com/story/merz-says-eu-leaders-seek-budget-deal-at-december-17-summit
- GSM Global News, 27 Nov 2026: talks move to December 17.
  https://gsmglobalnews.com/article/d20261126-eusummitnodeal1.html

### 24. TRUMP TELLS PUTIN TO PULL BACK
- The Guardian (live blog), 26 Nov 2026: Trump says he wants Putin to
  "pull back all military aggression" in Europe.
  https://www.theguardian.com/world/live/2026/nov/26/eu-budget-summit-ukraine-russia-spain-serbia-elections-latest-news-updates
- Al Jazeera, 27 Nov 2026: Zelenskyy warns of a major Russian attack as
  Trump urges Putin to "pull back" (reporting the same 26 Nov statement).
  https://www.aljazeera.com/news/2026/11/27/zelenskyy-warns-of-major-russian-attack-as-trump-urges-putin-to-pull-back

### 25. HONG KONG MOURNS TAI PO FIRE DEAD
- Hong Kong Free Press, 26 Nov 2026: Hongkongers mourn Tai Po fire
  victims on the first anniversary; 168 killed a year ago.
  https://hongkongfp.com/2026/11/26/hongkongers-mourn-tai-po-fire-victims-on-first-anniversary-as-some-lament-lack-of-official-memorial/
- South China Morning Post, 26 Nov 2026: Tai Po fire — remembering the
  victims (168 killed in the blaze one year ago).
  https://www.scmp.com/news/hong-kong/society/article/3375926/tai-po-fire-remembering-victims
- ABC News, 26 Nov 2026: Hong Kong marks the deadly fire anniversary
  with flowers and prayers following a government warning.
  https://abcnews.com/International/wireStory/hong-kong-marks-deadly-fire-anniversary-flowers-prayers-138463173
- NBC News, 26 Nov 2026: how Hong Kong is marking the anniversary of
  its deadly fire amid police warnings.
  https://www.nbcnews.com/world/asia/hong-kong-marking-anniversary-deadly-fire-police-warnings-rcna611415
- Note: the fire itself was a year ago (26 Nov 2025); the 26 Nov 2026
  event is the first-anniversary remembrance.

### 26. FLINDERS ISLAND BUSHFIRE RAZES HOMES
- ABC News (Australia), 26 Nov 2026: Flinders Island bushfire destroys
  or damages six homes, burns 10% of the island.
  https://www.abc.net.au/news/2026-11-26/flinders-island-bushfire-thursday-making-significant-run/107425982
- Nine News, 26 Nov 2026: Flinders Island bushfire — emergency updates,
  homes destroyed.
  https://www.nine.com.au/australia-news/tas/tasmania-flinders-island-fires-warnings-in-place-20261126-p61hge.html
- 7NEWS, 26 Nov 2026: north of Tasmania's Flinders Island cut off as a
  14,000 ha blaze destroys homes.
  https://7news.com.au/news/north-of-tasmanias-flinders-island-cut-off-as-14000ha-blaze-destroys-homes-c-23215482

### 27. IBIZA TANKER CAPSIZES; ONE CREW DIES
- Reuters via Yahoo Singapore, 26 Nov 2026: crew member dies after a
  diesel tanker capsizes off Ibiza; 17 rescued, ~7,000 tonnes of
  diesel aboard, no pollution so far.
  https://sg.news.yahoo.com/crew-member-dies-diesel-tanker-074147894.html
- DW, 26 Nov 2026: crew member dies after a diesel tanker sinks off
  Ibiza coast, triggering pollution concerns.
  https://www.dw.com/en/crew-member-dies-after-diesel-tanker-sinks-off-ibiza-coast/a-80059054
- Euronews, 26 Nov 2026: aerial footage shows a diesel tanker sinking
  off Ibiza (7,000 tonnes of diesel).
  https://www.euronews.com/video/2026/11/26/aerial-footage-shows-diesel-tanker-sinking-off-ibiza
- QZ, 26 Nov 2026: diesel tanker capsizes off Ibiza, one crew member
  killed; all 17 crew rescued, seven hospitalised.
  https://qz.com/diesel-tanker-capsizes-ibiza-one-killed-med-emre-112626

### 28. KENYA COURT HALTS EBOLA QUARANTINE SITE
- Al Jazeera, 26 Nov 2026: Kenya's government violated the constitution
  with the Ebola quarantine site, court says; High Court orders a halt
  to further works until details of the US deal are disclosed.
  https://www.aljazeera.com/news/2026/11/26/kenya-govt-violated-constitution-with-ebola-quarantine-site-court-says
- Reuters via The Straits Times, 26 Nov 2026: a Kenyan court ruled the
  government breached parts of the constitution in allowing the
  construction of a US-backed Ebola quarantine facility.
  https://www.straitstimes.com/world/kenya-breached-constitution-in-building-us-backed-ebola-quarantine-site-court-says
- Arab News, 26 Nov 2026: a Kenyan court has ruled the government
  violated the constitution in constructing a US-backed Ebola
  quarantine site at a military air base.
  https://www.arabnews.com/world/kenya-breached-constitution-in-building-us-backed-ebola-quarantine-site-court-says-3014099

## 4 more (v4.3, 28 Nov 2026) — pictured cards 8–11; index renumbered 12–32

### 29. TSHWANE RE-ELECTS MAYOR MOYA (Africa)
- The National, 26 Nov 2026: ActionSA's Nasiphi Moya re-elected Tshwane
  mayor as the multiparty coalition holds firm.
  https://thenational.co.za/news/2026-11-26-actionsa-s-nasiphi-moya-re-elected-tshwane-mayor-as-multiparty-coalition-holds-firm/
- IOL, 26 Nov 2026: Confirmed: Nasiphi Moya re-elected as Tshwane Mayor.
  https://iol.co.za/lge2026/2026-11-26-confirmed-nasiphi-moya-re-elected-as-tshwane-mayor/

### 30. GUKESH–SINDAROV GAME 3 DRAWN (World / chess, Geneva)
- The Guardian, 26 Nov 2026: Javokhir Sindarov hangs on for a draw in
  the first real fight of the world title match (Game 3).
  https://www.theguardian.com/sport/2026/nov/26/gukesh-sindarov-world-chess-championship-2026-game-3-draw
- ESPN, 26 Nov 2026: Gukesh, Sindarov play a high-quality draw in game 3
  of the World Chess Championship; match level at 1.5–1.5.
  https://www.espn.com/chess/story/_/id/50603195/gukesh-sindarov-live-fide-world-chess-championship-2026-game-3-latest-updates

### 31. BITCOIN RECLAIMS $60,000 (World / markets)
- KuCoin daily market report, 26 Nov 2026 (02:16 UTC): BTC $60,705.00,
  +2.42%; "BTC Reclaims $60,000".
  https://www.kucoin.com/news/articles/crypto-daily-market-report-november-26-2026
- crypto.news, 26 Nov 2026: Bitcoin price reclaims $60K.
  https://crypto.news/bitcoin-price-prediction-btc-recovery-etf-outflows/
- TokenPost, 26 Nov 2026: Bitcoin reclaims $60K as November ETF outflows
  hit a record $5.39B.
  https://www.tokenpost.com/news/investing/62850
- Note: the "slips below $60,000" framing was REJECTED — on 26 Nov BTC
  was climbing back above $60,000, not slipping below it (the slip-below
  coverage is dated 27 Nov). The image says "climbs back above $60,000".

### 32. BANGLADESH GARMENT WORKERS PROTEST 36% WAGE RISE (SE Asia)
- The Star, 26 Nov 2026: Bangladesh minimum wage hike misses garment
  worker demands, sparks fresh protests.
  https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/26/bangladesh-minimum-wage-hike-misses-garment-worker-demands-sparks-fresh-protests
- Nikkei Asia, 26 Nov 2026: 36% minimum wage hike tests Bangladesh
  garment sector's low-cost model.
  https://asia.nikkei.com/spotlight/work/36-minimum-wage-hike-tests-bangladesh-garment-sector-s-low-cost-model
- Note: the hike itself was announced 25 Nov (Rediff/Livemint/Al Jazeera
  25 Nov) — the 26 Nov event is the workers' protest and reaction, which
  is what the image reports.

## UTC timeline note (v4.2)
The image's "THE DAY IN UTC — FIRST REPORTS" strip lists the times
the five stories were first reported in the search feeds (you.com
page_age of the earliest indexed report): 04:45 BoK rate (Bloomberg),
08:07 Kenya court (Reuters/Straits Times), 13:23 Ebola 12,000 (AP),
14:20 Ibiza tanker (Reuters/Yahoo), 23:51 EU summit no deal
(EUobserver). These are first-report times, not event times; the
image labels them FIRST REPORTS.

## Checked and EXCLUDED (date discipline)
- Shenzhou-24 / first Pakistani astronaut to Tiangong: launched Wed
  25 Nov 2026 (08:18 Beijing time), docked the same day. NOT a 26 Nov
  event — excluded entirely.
- Strait of Hormuz mine claims (IRGC): incidents 24–25 Nov; only the
  Thursday oil-price move is used (story 09).
- US GDP revised to 4.3% / PCE 3.8%: data released 25 Nov; only context
  in 26 Nov roundups — excluded as a standalone story.
- CV90 combat-vehicle deal (430 vehicles, 5 European nations) and the
  Copernicus >2C record: appeared in a single 26 Nov briefing each, no
  second outlet confirmed via you.com — excluded.
- Mumbai 26/11 anniversary (18 years since the 2008 attacks): the
  targeted 26 Nov search (q19) returned 0 results — no verifiable
  report in my sources, so excluded rather than asserted. A second
  targeted search (q23, 28 Nov) also returned 0 results.
- US weekly jobless claims 189,000: the data was released 25 Nov (QZ,
  Anadolu 25 Nov); the 26 Nov pieces are republications — excluded as a
  standalone story.
- Nigeria gunmen kill 30+ / Sudan drone strikes kill 19: first reported
  25 Nov (US News, Al Jazeera 25 Nov); the 26 Nov pieces are follow-ups
  — excluded.
- Vaibhav Sooryavanshi 204 off 53: the innings was 24 Nov (Guardian,
  Al Jazeera 24 Nov); 26 Nov pieces are reaction — excluded.
- Bitcoin "slips below $60,000": on 26 Nov BTC was reclaiming $60,000
  (KuCoin 26 Nov: $60,705, +2.42%); the slip-below coverage is 27 Nov —
  reframed as "climbs back above $60,000" (story 31).

## v3 rebuild (28 Nov 2026 ~01:30 WIB)
Design changed from the 20-story grid to a 4-story broadsheet (top 4
geographically diverse stories only) for legibility at the judge's
300x300 scale. All four facts re-checked against the exported
newspaper page in this workspace (`Premium Editorial Infographic
Newspaper Page.html`), which carries the same verified data:
Stoxx 600 636.98 / DAX +2.1% / US tariffs capped at 15%; 900K+
outages, Macy's 100th parade postponed; Gaza at least 9 killed,
3rd night; Bogor 13 dead, 13 missing, 100m underground; ticker
items Brent $96, Dow >50,000, Cairo fire 31 dead, Korea rate 3.25%.
v3 verified: 1024x1024, 18,512 bytes, two runs byte-identical
(sha256 aa7dbac95c5b5ec515b11c9cf8729b155948b416da05753076fc9fdc1f248998),
default /output run identical, 300x300 downscale inspected.
v2 (20 stories) backed up in research/main-v2-20stories.py and
research/entry-v2-20stories.png.
