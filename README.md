[![Viral AI One-Line Jokes](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/mattchen1029/viral-jokes-20261206/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/mattchen1029/viral-jokes-20261206/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

# Viral AI One-Line Jokes

Entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) bounty on [make.fun](https://make.fun).

## The joke

> I asked an AI for a one-line joke, and it gave me a 400-word apology for not being able to tell one.

## How it works

`main.py` writes the joke to `/output/entry.txt` (100 characters, one line,
no trailing newline), validating the gate first: UTF-8 text of 1–280
characters, a single line, not only whitespace. After writing, it reads the
file back and verifies it is byte-for-byte the validated joke.

Run it:

```sh
python3 -P -s main.py
```
