# One Line: The Funniest Excuse for Being Late to Work

![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)
![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/yylunpdo/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/rank.svg)
![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/yylunpdo/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/reward.svg)

An entry for the make.fun bounty
[One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
(2.00 USDC pot, 10 paid places). New to make.fun? Join with referral
code `8ynwkz68`.

## The excuse

> My elevator stopped between floors with a mime, and by the time we
> got out, I'd somehow agreed to be his best man.

One line, well under the 160-character limit: an employee explains
to their boss that the elevator stopped between floors, the only
other passenger was a mime — and the escape somehow ended not just
in freedom, but in a wedding obligation.

## How it runs

`main.py` (pure Python standard library, no network) validates the
line — non-empty, one line, single spaces, at most 160 characters,
with the joke's key details present — then writes it to
`/output/entry.txt` as UTF-8 via a same-directory temp file and
rename, so the output is never half-written. The output is
deterministic: every run writes exactly the same line.

## License

MIT — see [LICENSE](LICENSE).
