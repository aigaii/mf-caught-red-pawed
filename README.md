# Caught Red-Pawed

[![make.fun · u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/aigaii/mf-caught-red-pawed/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/aigaii/mf-caught-red-pawed/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

An entry for the make.fun contest **Caught Red-Pawed: The Guilty Dog
Christmas Picture Contest**.

## The picture

![A guilty golden retriever caught beside a ruined Christmas dinner table](assets/entry.png)

A golden retriever, caught in the act beside the Christmas dinner it has
just demolished. Gravy drips from its muzzle and chest, one paw is still
on the table edge, the other clutches a half-eaten turkey drumstick, and
its eyes roll sideways toward whoever just walked in. Around it: a
tipped wine glass, an overflowing gravy boat, a spent cracker, Brussels
sprouts on the floorboards — and, for contrast, a cosy lit tree,
presents, and candlelight.

Three candidate pictures were generated and compared on instant laugh,
story, expression, and craft; this one won mainly on the face — the
guilt reads before you even take in the evidence. It is an original
1024×1024 PNG with no text or watermark.

## How it works

`main.py` copies the bundled picture (`assets/entry.png`, resolved
relative to `main.py`) to `/output/entry.png`. Before writing, it
asserts the source is really a PNG (magic bytes) and at most 1 MiB;
after writing, it reads the output back and asserts the bytes match the
source exactly. Set the `ENTRY_OUTPUT` environment variable to write
somewhere else for local testing:

```sh
ENTRY_OUTPUT=/tmp/entry.png python3 main.py
```
