# The fridge keeps the receipts

[![make.fun · u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/WQLMr/fridge-salad-funeral-1227/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/WQLMr/fridge-salad-funeral-1227/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

Bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e

Nobody knows your eating habits like the appliance that watches
them expire. This entry lets the fridge deliver the verdict itself,
in one line.

The joke runs on a weekly clock. On Sunday, salad is bought for the
"new you" who is definitely going to eat it this time. By Thursday,
the fridge is holding that salad's funeral — right beside the cheese
the "old you" had no trouble finishing at all.

## How the program works

`main.py` stores the line as three named beats:

- the Sunday purchase, full of good intentions,
- the Thursday ceremony, narrated by the fridge,
- the cheese, standing by as evidence.

A build step joins the beats around a semicolon hinge, a check step
validates the result, and the finished line lands in
`/output/entry.txt` followed by a newline.

## Output

Running the program prints the line and its character count, and
leaves the identical single line in `/output/entry.txt` for judging.

## Build and verification

No build step and no third-party packages: the entry runs on the
Python standard library alone. From this directory, run:

```sh
python3 -P -s main.py
```

Verified locally on 2026-12-27: the run succeeds, the output file
contains exactly one line, and the sentence measures 121 characters
(122 including the trailing newline), comfortably inside the
1-280 character window. The check in `main.py` re-validates the
single-line shape and the length window on every run, so a future
edit cannot silently produce an empty or over-long verdict.
