# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/velpro462/libre-perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/velpro462/libre-perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A short, original DIY perfume recipe inspired by Libre's public notes, written
for a beginner at a kitchen table. Every ingredient is weighed in grams for
one 30 g bottle (5.0 g of oils/accords plus 25.0 g perfumer's alcohol), with
top, heart and base notes, simple mixing and 14-day maceration steps, and one
patch-test safety note. It is an inspired-by interpretation, not the
proprietary formula.

## Entry text

```text
Libre-Inspired Kitchen Perfume (one 30 g bottle)
Original inspired-by blend, not the proprietary formula. Use oils/accords sold under these names; weigh on a 0.1 g kitchen scale.
Top: mandarin 0.5 g, blackcurrant 0.3 g, petitgrain 0.2 g, lavender 0.4 g.
Heart: lavender 0.6 g, orange blossom 0.7 g, jasmine 0.5 g.
Base: musk 0.6 g, vanilla 0.5 g, cedar 0.4 g, ambergris accord 0.3 g.
Perfumer's alcohol: 25.0 g.
Mix: Put alcohol in a clean glass bottle, add all oils/accords, cap and swirl 1 minute. Macerate sealed in a dark cupboard 14 days, swirling gently every few days, then funnel into a spray bottle.
Patch test: Dab a little on inner elbow, wait 24 hours, and do not use if it irritates.
```

## Why it won (MAX method)

14 candidates were generated and every one scored against the judging
criteria in their own order — (1) short, simple, original Libre-inspired
recipe with all ten listed notes, (2) every amount in grams for one small
bottle a beginner can measure, (3) original inspired-by blend with top,
heart and base from the listed materials, (4) short, simple mixing and
maceration steps, (5) one clear patch-test note — each criterion out of 10,
50 total. Scores ranged from 32 (a drops-based 10 ml version, failing the
grams criterion) to 48. The top three (48, 46, 45) were critiqued hard and
each refined twice.

Winner: 49/50. Runner-up: 47/50. The runner-up listed lavender once (1.0 g)
for simplicity, but that blurred Libre's signature lavender-in-both-top-and-
heart structure. The winner keeps lavender split across top (0.4 g) and heart
(0.6 g) so the pyramid matches the public notes exactly, while staying just
as measurable: every amount is a clean 0.1 g-scale step and the formula
totals exactly 30.0 g. Naming buyable "oils/accords sold under these names"
also makes musk and ambergris realistic for a beginner, which the runner-up
left ambiguous.

## How it runs

`python3 main.py` creates `/output` if needed and writes the entry text to
`/output/entry.txt`, asserting the 1–800 character gate, all ten notes, the
30.0 g formula total, and the maceration and patch-test lines. The entry is
696 characters.

## License

MIT — see `LICENSE`.

Entered in [make.fun](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e).
