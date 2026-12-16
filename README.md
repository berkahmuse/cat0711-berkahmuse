# 3 A.M. Incident Report — berkahmuse

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/berkahmuse/cat0711-berkahmuse/rank.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/berkahmuse/cat0711-berkahmuse/reward.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

Entry for the make.fun competition
[The Funniest One-Line Text From Your Cat at 3 A.M.](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60).

## Idea

No empty-bowl complaint: the cat is on night patrol and texts a dry
incident report instead. Three specific observations — the fridge, the
plant, the human's twitching foot — escalate to an unjustified bite
taken "out of caution", and the cat signs off with a cheerful
"sleep tight" as if it has done everyone a favour. The twelve
candidates and the two-order internal duel that picked this line are
recorded in [DUEL.md](DUEL.md).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write `entry.txt` somewhere else:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only, deterministic, exactly one line of
1–120 characters, validated before writing.
