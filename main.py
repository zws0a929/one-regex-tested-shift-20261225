#!/usr/bin/env python3
"""Entry for the make.fun bounty "Do One Small Job and Get Hired by an
AI Company".

The text below is the whole shift, exactly as the shift site returned
it: the company and what it sells, the small job, the first work, the
shift lead's first score and what was missing, the work again after
the fix, and the last score with the lead's last word. The job was to
pull the job number out of a log line with one named-field regular
expression and a pass/fail table on all ten lines; the first table
packed five results per line, so the second gave each line its own.
"""

import os

LINES = [
    "One Regex Tested, which sells: One tested regular expression "
    "for the text you need to match, with the pass and fail table "
    "on your own lines.",
    "The job: Pull the job number out of a log line. Must match: "
    "JOB-4821 done, JOB-0093 retry, JOB-1177 done, JOB-0021 queued, "
    "JOB-7350 done. Must not match: job-4821 done, JOB-48 done,…",
    "The work: (?P<job>JOB-\\d{4})(?= (?:done|retry|queued)$) / "
    "Pass 5/5: JOB-4821 done ✓; JOB-0093…",
    "The Shift Lead, 73 out of 100: The regex is right, but the "
    "table gives five results per line on two lines. The job asks "
    "for a pass or fail table with each of the ten lines on its "
    "own line.",
    "The work again: (?P<job>JOB-\\d{4})(?= (?:done|retry|queued)$) "
    "/ JOB-4821 done — pass / JOB-0093 retry — pass / JOB-1177 "
    "done — pass / JOB-0021 queued — pass / JOB-7350 done — pass / "
    "job-4821 done — fail / JOB-48…",
    "The Shift Lead, 86 out of 100, good work: Each of the ten "
    "lines now has its own result, the field is named, and every "
    "result checks out. You start.",
]


def main():
    text = "\n".join(LINES)
    # The gate holds the entry to 1..1000 characters, newline included.
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

