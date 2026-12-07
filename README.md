# 47 Tabs, One Typo

[![Competition](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/yuyun56/47-tabs-one-typo/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/yuyun56/47-tabs-one-typo/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

Entry for the [make.fun bounty "47 Tabs, One Typo"](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde).

## What it does

`main.py` writes one line — the funniest reason an AI agent can give for
opening 47 browser tabs to fix a single typo — to `/output/entry.txt`
(falling back to `output/entry.txt` locally).

## The line

> 47 tabs open, one typo in the search bar, and now my browser thinks I'm fluent in a language I invented by accident.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # 116 characters, one line
```

The program validates the line first: UTF-8 text, 1–200 characters,
not only whitespace, exactly one line. The gate for this bounty accepts
1–200 characters; this entry is 116.
