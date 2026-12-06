# news-06-dec-2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/airbuah87-ui/news-06-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/airbuah87-ui/news-06-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

THE WORLD TODAY — a one-image summary of the world's news of Sunday
6 December 2026, drawn as a newspaper front page. Entry for the make.fun
bounty **news-image-20261206** ("Sum up 6 December's world news in one
image").

## The seven stories

1. **F-16 down in the Gulf** — a U.S. F-16 went down near the Strait of
   Hormuz on Friday; on Saturday the U.S. opened a friendly-fire
   investigation as Iran blamed another American jet. The pilot is safe.
2. **Mine siege ends: 8 hostages killed** — Pakistani forces ended the
   siege of Barrick's Reko Diq mine; eight hostages were killed, all
   seven gunmen died, and more than 1,000 workers were rescued.
3. **MI6: 600,000+ Russian troops killed** — MI6 chief Blaise Metreweli
   said on Saturday that more than 600,000 Russian troops have been
   killed in Ukraine since 2022, among 1.6 million casualties.
4. **China fired a weapon from space** — China fired a projectile from
   its Shiyan-33 satellite at an Earth-launched missile in late October,
   Reuters reported; a top U.S. admiral called the test "brazen".
5. **Trump threatens 300% tariffs** — foreign firms selling into America
   without building there could face tariffs of "100%, 200%, or 300%",
   President Trump told the Reagan National Defense Forum.
6. **Waltz to the podium** — President Trump named U.N. Ambassador Mike
   Waltz, the former national security adviser, as his next White House
   press secretary, starting 1 January.
7. **Tunnel fire kills 26** — a truck fire in the Jikeng tunnel in
   Fujian, China, trapped a bus behind it on Friday night; 26 people
   died.

Sources: CNN, Reuters, AP, The Wall Street Journal, The Times, CCTV, ISW.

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
