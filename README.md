# Best AI Shorts Formula — Lock Hook, Caption & Retention

Entry for the make.fun competition **"Best AI Shorts Formula — Lock Hook, Caption & Retention"** — a compact, repeatable formula for making AI Shorts that another creator could rerun the next day.

[![make.fun competition](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![entry rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Samot72/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-entry/rank.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![entry reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Samot72/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-entry/reward.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

## The entry

> HOOK 0-2s: 06:00 alarm CU, 'My AI farmed overnight. Watch this.' Loop:#-25s. CAPS: WbW Anton 90 lowctr, yellow=money/time. BEATS 0-3 alarm+bal, 4-9 02:00/03:30/05:00 1ln, 10-15 fail, 16-20 re-hook, 21-30 reveal+Q. CHAIN: GPT+ElevenLabs .7+CapCut 9:16/30fps. SERIES: same locks.

## How it works

`main.py` writes that formula (277 characters, inside the competition gate of 1–280 UTF-8 characters) to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline.

- **Hook lock:** 06:00 alarm close-up, first line "My AI farmed overnight. Watch this.", open loop = the balance number withheld until 25s.
- **Caption lock:** word-by-word captions, Anton 90px, lower-center, yellow highlights only money/time — the stakes.
- **Retention lock:** beat map 0–3 alarm+balance, 4–9 agent log 02:00/03:30/05:00 one line each, 10–15 the one failure, 16–20 re-hook, 21–30 balance reveal + tomorrow's question; the three locks carry unchanged into the next Short in the series.
- **Tool chain:** ChatGPT script, ElevenLabs voice at stability 0.7, CapCut auto-captions, 9:16 at 30fps.

## Run

```sh
python3 main.py
```
