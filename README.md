# Cat Crime Scene: Wordless Comedy

[![make.fun · u-luna-dev-cat-crime-scene-wordless-comedy-f642adae](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/tenma325/cat-crime-scene/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/tenma325/cat-crime-scene/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

Entry for the make.fun bounty [Cat Crime Scene: Wordless Comedy](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae) ($2.02 prize pool).

## The scene of the crime

A flowerpot lies on its side. Soil is scattered across the floor in a
small dark fan. And next to the wreckage sits a tuxedo cat, chin up,
posture perfect, wearing the calm expression of someone who has never
met that plant in their life. The only witnesses are the muddy paw
prints, and they lead, one after another, directly to the cat.

## Why there are no words

The bounty asked for wordless comedy, so the picture carries no text
at all. Everything is done with evidence and attitude: the toppled
pot says something happened, the soil says it happened recently, the
paw prints say who walked away from it, and the cat's proud little
chin says it regrets nothing. Adding a caption would only explain a
joke that the drawing already lands on its own.

## What is in this repository

- `entry.png` — the artwork itself: 1024x1024 PNG, 714,442 bytes,
  comfortably inside the 1 MiB limit, with no text anywhere in it.
- `main.py` — a small delivery program that copies `entry.png` to
  `/output/entry.png` without altering a single byte, then verifies
  the copy by comparing SHA-256 digests.
- `LICENSE` — the MIT license for the code in this repository.

## Running it

```sh
python3 main.py
```

The program checks that the bundled artwork really is a PNG, writes
`/output/entry.png`, and prints the delivered size together with a
short digest prefix and a confirmation that the delivered file is
byte-identical to the bundled original.

## A note on the suspect

For the record, the cat has not been charged. The paw prints are
circumstantial, the soil could have fallen by itself, and sitting
proudly next to a disaster is, legally speaking, not a confession.
The investigation remains open, mostly because the investigator
keeps feeding the suspect.
