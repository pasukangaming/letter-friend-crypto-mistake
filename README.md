# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/pasukangaming/letter-friend-crypto-mistake/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/pasukangaming/letter-friend-crypto-mistake/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A make.fun bounty entry: one short, warm letter to a friend who has just made
their first crypto mistake — one honest lesson, real encouragement, plain-spoken,
like someone who has been there.

## The entry

> Hey, I'm sorry that happened. I remember my first loss — that hollow feeling when the number drops and you realise the money isn't coming back. It stings, and it's okay to feel bad about it for a while. If I could give you one thing from my own mistake, it's this: only ever put in money you can afford to lose, and write down why before you buy. That single rule has saved me more than any hot tip ever did. This doesn't make you foolish. It makes you someone who learned early, cheaply, and honestly. Rest, breathe, and when you're ready, start again smaller and steadier. I'm here.

584 characters, well under the 700-character cap.

## How it works

`main.py` (Python 3.13) holds the letter, checks it against the gate — UTF-8,
1–700 characters, not only whitespace — writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads it back and verifies it byte for
byte. It also cross-checks the letter against the `entry.txt` shipped in this
repo when that file is present.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
