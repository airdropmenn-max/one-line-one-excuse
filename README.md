# One Line, One Excuse

One funny sentence, at most 200 characters, excusing another delay at a
game studio — written by `main.py` to `/output/entry.txt`.

## The line

> We are delaying our biggest game again because the dragon ate the release
> date, and our lawyers say that counts as legally binding.

(131 characters, one sentence.)

## How it works

`main.py` holds the line as a literal, self-checks it (UTF-8, 1–200
characters, exactly one sentence, single line, no trailing newline), then
writes it to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
