# news-06-dec-2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/airbuah87-ui/news-06-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/airbuah87-ui/news-06-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

THE WORLD TODAY — a one-image summary of the world's news of Sunday
6 December 2026, drawn as a newspaper front page. Entry for the make.fun
bounty **news-image-20261206** ("Sum up 6 December's world news in one
image").

## The forty-one stories — 33 full + 8 in brief

**Lead:** F-16 down in the Gulf — a U.S. F-16 went down near the Strait
of Hormuz on Friday; on Saturday the U.S. opened a friendly-fire
investigation as Iran blamed another American jet. The pilot is safe.

**Medium:** Mine siege ends, 8 hostages killed (Reko Diq, Pakistan) ·
MI6: 600,000+ Russian troops killed in Ukraine since 2022.

**Grid (30):** China fired a weapon from space · Trump threatens 300%
tariffs · Tunnel fire kills 26 (Fujian) · Russia hits Kyiv and Dnipro
dam, at least 12 killed · China purge reaches the Politburo · Kim's
beach camp sparks row · Iran hit 15 U.S.-escorted ships · Chinese
hackers breach CIA, FBI · Huang grilled over China chips · Gaza force
"within a month" · Tianwen-2 samples asteroid Kamo'oalewa · HIV drug
reaches Zambia at $40 · Cognition raises $3B at $78B · U.S. sheds
6,000 jobs · Wall St slumps on AI sell-off · Judge strikes down
refugee rule · Chelsea thrash Liverpool 3–0 · Hadjar takes first F1
pole · Nigeria: 30+ killed in Plateau attacks · Tunisia: 23 migrants
drown off Chebba · Trump issues 63 pardons · Kennedy Center main hall
shuts 2 years · Defence budget split in two · Energy permit overhaul
signed · Solidigm scraps $45B New York plant · Alibaba opens Qwen4
1M-token model · Utah stuns Texas Tech 34–33 · Japan raises
skilled-visa income floor · Ireland beat Poland, Brazil bound ·
Allies to Putin: set a date for peace talks.

**IN BRIEF (8):** Bitcoin steadies near $44,000 · Fort Hood execution
called "barbaric" · Doha frustration over unclear Iran exit · Gambia
votes with marbles · Zagreb dachshund parade · González returns to
Venezuela · Saudi hits back at Houthis · Belgium coalition talks.

**Drawn scenes (8):** F-16 over the Gulf · Shiyan-33 satellite ·
Jikeng tunnel fire · asteroid Kamo'oalewa · AI chip · Friday's market
sell-off · Stamford Bridge pitch · Abu Dhabi GP car. All scenes are
simple Pillow illustrations, not photographs.

Sources: CNN, Reuters, AP, The Wall Street Journal, The Times, CCTV,
ISW, USA Today, The Guardian, and the outlets documented in
`news-06dec-research.md` (kept outside this repo).

## How it is made

`render.py` (Python 3 + Pillow, no network) draws the 1024×1024 front
page and writes `entry.png`. `main.ts` (Node 22, standard library only)
copies `entry.png` to the output directory after checking the image gate
(whole PNG, 1024×1024, at most 1 MiB). Both steps are deterministic:
two runs produce byte-identical files.

## Run it

```sh
python3 render.py        # writes entry.png (1024x1024)
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
