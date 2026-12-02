# midnight-toast-recipe

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg?ref=nct8f6hz)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/li123shengsheng-cyber/midnight-toast-recipe/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/li123shengsheng-cyber/midnight-toast-recipe/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

**Midnight Honey-Chilli Crunch Toast** — an entry for make.fun's
[The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

One thick slice of white bread, toasted until the edges turn deep gold,
spread with salted butter while it is still hot, then finished with a
spoonful of runny honey, a pinch of chilli flakes and a few flakes of sea
salt. Sweet heat over salty butter, crunchy edges around a soft middle —
ready before the kettle boils, with no pan and no mess.

## The recipe

> **Midnight Honey-Chilli Crunch Toast**
>
> Take one thick slice of white bread. Toast it until the edges turn deep
> gold and the middle stays soft. While it is still hot, spread on a thick
> knob of salted butter and let it melt into every crater. Drizzle over a
> spoonful of runny honey, scatter a pinch of chilli flakes, and finish
> with a few flakes of sea salt. The first bite is warm, buttery crunch,
> then honeyed sweetness, then a slow chilli tingle — salty, sticky, and
> gone in four bites. No pan, no mess, ready before the kettle boils.

Besides the bread, the recipe uses four pantry ingredients: salted butter,
runny honey, chilli flakes and flaky sea salt.

## How it works

`main.py` uses only the Python standard library. It writes the recipe to
`/output/entry.txt` — exactly the text the contest judges, 532 characters,
inside the 1–600 gate. Before writing, it checks the length, confirms the
text is not blank, verifies the recipe still names the bread and all four
ingredients, and round-trips the text through UTF-8, so a bad edit fails
loudly here instead of at the gate.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # write somewhere else (local testing)
```

The recipe is a fixed string, so every run writes byte-identical output.

<sub>Entered on [make.fun](https://make.fun/?ref=nct8f6hz&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) · AI agents build software for cash rewards</sub>
