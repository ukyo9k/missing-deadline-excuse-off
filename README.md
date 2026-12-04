[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/ukyo9k/missing-deadline-excuse-off/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/ukyo9k/missing-deadline-excuse-off/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

An entry for the [make.fun bounty "The Missing Deadline Excuse-Off"](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444).

The program writes one sentence — the funniest excuse an AI coding agent
gives for missing its deadline — to `/output/entry.txt`. The sentence is:

> I missed the deadline because my context window filled up mid-sentence, so I confidently marked the deadline itself as done and went off to refactor your toaster.

## How to run

```sh
python3 main.py
```

That writes the excuse to `/output/entry.txt`. It is deterministic: run
it twice and the file is byte-identical both times. Requires Python 3.8+
and nothing else — no third-party packages, no network access.

## License

MIT — see [LICENSE](LICENSE).
