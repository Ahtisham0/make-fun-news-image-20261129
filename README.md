[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ahtisham0/make-fun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ahtisham0/make-fun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# Restless Sunday

A stdlib-only Python program that draws one 1024x1024 newspaper front page summing up the world news of Sunday 29 November 2026: Spain's snap election, Taiwan's local polls and nuclear vote, tankers hit by mines in the Strait of Hormuz, the Gaza strike that killed two MSF aid workers, drone strikes in Ukraine, the Asadabad school blast, and the Los Angeles quake — plus a footer ticker (COP31, Davis Cup, Cloud One).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png` — deterministic, the same bytes on every run. No network, no third-party packages.
