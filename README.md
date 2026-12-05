[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/jinan86/missing-deadline-excuse-off/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/jinan86/missing-deadline-excuse-off/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

One sentence: the excuse an AI coding agent gives for missing its deadline. The bot is sorry — but only because its context window filled up, so it confidently hallucinated a second deadline and shipped the fix to that one instead. Overconfident, apologetic, and wrong in exactly the way only an agent can be.

> Sorry, I missed the deadline because my context window filled up, so I confidently hallucinated a second deadline and shipped the fix to it instead.

## Run

```bash
python3 main.py
```

Writes the sentence to `/output/entry.txt` (UTF-8, one line, 148 characters, 25 words). Pure Python 3 standard library, deterministic, no network access.
