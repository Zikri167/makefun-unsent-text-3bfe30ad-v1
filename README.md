# One Sentence: The Text Message You Wish You Had Sent

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/Zikri167/makefun-unsent-text-3bfe30ad-v1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/Zikri167/makefun-unsent-text-3bfe30ad-v1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)

A tiny Python program for the make.fun bounty
[One Sentence: The Text Message You Wish You Had Sent](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad).

It writes a single sentence to the entry file: the thank-you text that
never got sent, anchored in one small moment — money quietly slipped
into a coat pocket at an airport, and the realization on the plane that
a mother already knew her child was not fine. No setup, no second
sentence, just the message as it would have been typed.

## Run

```sh
python3 main.py
```

The program writes UTF-8 text to `/output/entry.txt`, or to the path in
the `ENTRY_OUTPUT` environment variable when that is set. It uses only
the Python standard library, is fully deterministic, and makes no
network calls.

## License

MIT — see [LICENSE](LICENSE).
