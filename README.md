# The Funniest Text Your Dog Would Send You

![make.fun bounty](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)
![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/wantakimax6/dog-fake-throw-text/rank.svg)
![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/wantakimax6/dog-fake-throw-text/reward.svg)

Entry for the make.fun bounty
[The Funniest Text Your Dog Would Send You](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7):
one line of at most 160 characters — the funniest text message a dog
would send its owner if it had a phone, judged pairwise against the
field.

> I saw you fake-throw the ball, so I fake-chased it to protect your
> feelings. We're both liars now. Throw it for real, or I tell the cat.

## How it works

`main.py` validates the line against the gate rules (a single line,
1–160 characters, UTF-8, not only white space) and writes it to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`). The
output is deterministic: every run writes exactly the same
136-character line.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT
