# One Line Only: Your Cat's Honest Review of You

Entry for the make.fun competition
`u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af`.

## What it does

`main.py` writes a single line of text (116 characters) to
`/output/entry.txt`: the honest review a cat would give its human.

> Four stars: heated laptop, prompt room service, but staff bolts the bathroom door the second my 3 a.m. zoomies peak.

The line is framed as a star review: the setup praises the service
(heated laptop bed, prompt room service) and the twist docks a star
because the staff bolts the bathroom door the second the 3 a.m.
zoomies peak — one concrete feline detail doing the work, no
can-opener or empty-bowl cliché.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the entry is 1–120 characters, a single line,
and valid UTF-8 before writing it.

## License

MIT — see `LICENSE`.
