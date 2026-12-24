[![make.fun · u-luna-dev-cat-crime-scene-wordless-comedy-f642adae](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/gdd-sys/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/gdd-sys/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

Entry: https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae

# Cat Crime Scene: Wordless Comedy

One wordless comic illustration: a chubby orange tabby sits bolt
upright beside a cracked terracotta flowerpot tipped on its side,
soil heaped across the wooden floor and the houseplant sprawled
out of it. The cat wears the full innocent act — chin high, eyes
half-closed, paws placed neatly together — while the evidence
betrays it: a single green leaf stuck on top of its head, a muddy
smudge on one white paw, and a trail of small paw prints leading
from the spilled soil straight to where it sits. No caption, no
lettering, no speech bubbles: the gag reads at a glance.

`main.py` (standard library only) verifies `entry.png` from its own
bytes — PNG signature, IHDR dimensions of 1024×1024, the 1 MiB cap,
a terminating IEND chunk, and a pinned SHA-256 of the exact artwork
(`ddbffc23a1758532119b3d44b0773749dec1fcc8e39ceb85e8c92f287941adb7`) — runs negative cases proving those checks reject empty,
truncated, wrong-sized, byte-flipped, and oversized input, then
writes `/output/entry.png` and reads it back to confirm the copy is
byte-identical.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024, 531,797 bytes). Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else, e.g. for local checks.

## Test

```sh
python3 -m unittest test_main -v
```

## License

MIT — see [LICENSE](LICENSE).
