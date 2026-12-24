# No Humans — Knock Twice

[![make.fun bounty](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/Hasanrdp/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/Hasanrdp/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

Entry for the make.fun bounty
[A Cat Secretly Running a Christmas Bakery: Picture Contest](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf).

An orange tabby in a floury apron and a slipped Santa hat stands on a
stool behind the counter, caught mid-shift: one paw pressed to its lips,
the other pulling open an oven of star cookies. Mince pies, a gingerbread
house, string lights and a snowy window fill the bakery, flour pawprints
cross the counter, and at the little back door three mice in scarves queue
with a coin under a hand-lettered sign: **NO HUMANS — KNOCK TWICE**.

## How it runs

`main.py` (standard library only) copies the shipped picture
`bakery.jpg` — a 1024×1024 JPEG under the 1 MiB gate — byte for byte to
`/output/entry.png`, verifying the pinned size and SHA-256 before it
writes. Every run produces the identical image: no network, no
randomness, no Pillow.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
