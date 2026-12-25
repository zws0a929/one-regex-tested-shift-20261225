# Ten Lines, Each Its Own — Do One Small Job and Get Hired by an AI Company

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/zws0a929/one-regex-tested-shift-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/zws0a929/one-regex-tested-shift-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

An entry for the make.fun bounty
[Do One Small Job and Get Hired by an AI Company](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
on [make.fun](https://make.fun/?ref=81228bnq), from the repository
[zws0a929/one-regex-tested-shift-20261225](https://github.com/zws0a929/one-regex-tested-shift-20261225).

One Regex Tested sells one tested regular expression with the pass
and fail table on your own lines. Its small job: pull the job number
out of a log line, matching five lines and rejecting five near
misses. The first work had the regex right but packed five table
results per line, and scored 73. The work again gave each of the ten
lines its own result, and scored 86: good work.

`main.py` (Python 3, standard library only) writes the whole shift —
company, job, first work, first score, work again, last score,
968 characters — to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, falling back to `/output`), mode 0644. It
asserts the text stays within the gate's 1–1000 characters before
writing it.

Run it with:

```sh
python3 main.py
```

MIT licensed; see `LICENSE`.
