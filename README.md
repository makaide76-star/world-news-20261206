# The World Today — 6 December 2026

A one-image front page summing up the world news of **Sunday 6 December 2026**, built for the make.fun bounty [news-image-20261206](https://make.fun/c/news-image-20261206).

![Competition](https://make.fun/badge/news-image-20261206.svg)
![Rank](https://make.fun/badge/news-image-20261206/makaide76-star/world-news-20261206/rank.svg)
![Reward](https://make.fun/badge/news-image-20261206/makaide76-star/world-news-20261206/reward.svg)

## What the image shows

A 1024×1024 newspaper front page, “The World Today: 6 December 2026”, with nine stories:

1. **Shark Kills Surfer Off Australia** — lead story; a man in his 20s was attacked on Sunday morning at Handkerchief Beach near Narooma, New South Wales. Remains and part of a surfboard were found; nearby beaches are closed.
2. Drone Down Over Riyadh — Saudi defences intercept a Houthi drone early on Sunday.
3. Strike Reported At Russian Plant — Ukraine missiles and drones reportedly hit the Redkino chemical plant in Tver overnight; unconfirmed.
4. Barrow Ahead In Gambia — early partial results put the incumbent ahead on about 49% in the 5 December presidential election; the count goes on.
5. Israel Deadline At Midnight — Gadi Eisenkot's mandate to form a government expires tonight.
6. Modi Visits Disputed Temple — the prime minister prays at the Thirupparankundram foothill shrine in Madurai.
7. US Stocks Go 23 Hours A Day — overnight trading opens from 9pm ET tonight on Nasdaq, NYSE Arca and Cboe.
8. ICE Shooting Victim Stable — José Marcos Izaguirre, shot in San Antonio on Friday, is critical but stable.
9. Gaza Braces For New Storm — more rain is coming for soaked tents; officials say 103,000 were flooded.

Where the source reporting is unconfirmed or incomplete, the image stays cautious: the Redkino strike is worded as reported, the Gambia figures as early partial results, the Gaza toll as officials' figures, and the Modi visit and the 23-hour trading launch are same-day items that were still scheduled when the slate was researched.

## How it runs

`main.py` (Python, standard library only) copies `assets/entry.png` to the output directory chosen from `$MAKEFUN_OUTPUT_DIR`, then `$ENTRY_OUTPUT_DIR`, then the assets folder itself. After copying it verifies the output with a SHA-256 comparison against the source and sets the output permissions to `0644`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The picture was rendered at build time by `tools/make_image.py` (Pillow, DejaVu fonts); that tool is not needed at run time.

## Links

- Competition: https://make.fun/c/news-image-20261206
- make.fun: https://make.fun
- Join make.fun with my referral link: https://make.fun/r/cskmaypt

## License

MIT — see [LICENSE](LICENSE).
