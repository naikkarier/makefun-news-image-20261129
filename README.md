# Sum up 29 November's world news in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/naikkarier/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/naikkarier/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image summing up the world's news of Sunday 29 November 2026, for the [make.fun](https://make.fun/bounty/news-image-20261129) bounty "Sum up 29 November's world news in one image".

## The image

A one-page newspaper, "THE WORLD TODAY", dated Sunday 29 November 2026, with 29 dated stories across 7 regions:

- Hero: Spain votes in a snap election with the far right in sight of power, and a magnitude 5.0 earthquake shakes Los Angeles, the biggest there since 2014.
- Wire: 27 dated items in three columns, tagged by region (Middle East, Europe, Asia, Americas, Africa, Tech, Sport), from Reuters, BBC, The Times, Anadolu Agency, Yonhap and USA Today.

Every headline was checked live on 29 November 2026. The image is 1024 by 1024 pixels and under 1 MiB.

## How it runs

`render.py` draws the front page with PIL into `entry.png` (fully deterministic: no clock, no random numbers, no network). `main.py` validates the image (at most 1 MiB, exactly 1024 by 1024, complete PNG chunk stream) and copies it to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader), so two runs write the same bytes.
