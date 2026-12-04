# makefun-news-image-1204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/victory-c/makefun-news-image-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/victory-c/makefun-news-image-1204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**The World Brief** is an illustrated front page for Friday, 4 December 2026. It leads with Iran's claims about shipping in the Strait of Hormuz and covers Gaza's flooded camps, Kim Jong Un's return from China, Ethiopia's constitutional overhaul, U.S. payrolls, Russia's diplomatic dispute over Ukraine, and the Mercosur summit.

The renderer draws every illustration and rasterizes the bundled DejaVu typefaces with Python's standard library. It produces a deterministic 1024 × 1024 PNG with no network access. The fonts carry their [own license](fonts/LICENSE.txt).

Reporting behind the edition

- Iran's tanker claim and Tehran's trade talks. [Associated Press](https://apnews.com/article/ccff1468a2a8e87631164e28f37b5ffc)
- Storm damage and the UN appeal for aid access in Gaza. [Al Jazeera](https://www.aljazeera.com/amp/news/2026/12/4/israel-and-hamas-urged-to-remove-obstacles-to-aid-as-storms-batter-gaza)
- Kim's return to North Korea after his first state visit to China. [Reuters via ThePrint](https://theprint.in/world/north-koreas-kim-says-china-visit-advanced-ties-to-new-stage-returns-home/3117212/)
- Ethiopia's constitutional transition and the Dec. 8 effective date. [Abay Times](https://abaytimes.com/politics/parliament-votes-to-bring-amended-constitution-into-force)
- November payrolls and unemployment in the United States. [U.S. Department of Labor](https://www.dol.gov/newsroom/economicdata/empsit_12042026.pdf)
- Russia's summoning of the British and French ambassadors. [Associated Press](https://apnews.com/article/c606fcae1792b753814ccee4c27555ee)
- The Mercosur summit in Montevideo and the dispute over trade policy. [Reuters via The Star](https://www.thestar.com.my/news/world/2026/12/04/south-america039s-mercosur-leaders-gather-amid-milei-lula-tensions-trade-disputes)

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
# Open out/entry.png.
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dsps50bd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
