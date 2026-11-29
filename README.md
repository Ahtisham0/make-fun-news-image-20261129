# The World in One Page — Sunday 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Ahtisham0/make-fun-news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Ahtisham0/make-fun-news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

A newspaper front page for Sunday 29 November 2026, drawn from scratch in
pure Python (standard library only, no PIL, no network). `main.py` hand-builds
a small 5x7 bitmap font, draws the masthead, lead story and six more stories
with simple motifs, and hand-encodes a deterministic 1024x1024 PNG.

## The day's news in the image

- **Spain** — snap general election: 38.7 million voters decide 350 seats,
  PP leading (lead story)
- **Taiwan** — KMT wins local polls (11 of 22); nuclear referendum passes 62-38
- **Strait of Hormuz** — two tankers explode and burn after hitting mines near
  Khasab; Iran says it downed a drone
- **Gaza** — Israeli strike kills two MSF clinic workers; funerals in Gaza
  City; MSF toll now 17
- **Ukraine** — Russian drone strikes kill 10 civilians (7 in Nizhyn); Kyiv
  sank the corvette Merkury with a sea drone
- **Afghanistan** — explosives-depot blast in Asadabad, Kunar: 10 killed,
  110 wounded, mostly children
- **Los Angeles** — magnitude 5.0 quake off Manhattan Beach, felt across LA,
  no major damage

Footer ticker: COP31 climate deal rejected, Spain into the Davis Cup final,
Cloud One breach.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png` (1024x1024, deterministic: two runs produce
byte-identical output). Runs in well under a few seconds with no network.

## Licence

MIT — see `LICENSE`.
