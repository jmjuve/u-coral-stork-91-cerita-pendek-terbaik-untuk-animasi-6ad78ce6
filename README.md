# Cerita Pendek Terbaik untuk Animasi AI

![make.fun](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)
![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/jmjuve/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/rank.svg)
![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/jmjuve/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/reward.svg)

Bounty: [Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) on [make.fun](https://make.fun)

## The story

An original Indonesian short story, written to be turned into an AI
animation: Nenek Sari sews the sky each night, patching the dark holes
where the moon leaks through — until the last thread snaps and the moon
falls into her yard, warm as fresh bread. A complete arc in under 1000
characters: a vivid character, concrete scenes an animator can draw shot
by shot, and a turn that lands.

## How it works

`main.py` (Python 3, stdlib only) writes the story to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `output/entry.txt`):

- validates the entry against the gate (UTF-8, 1–1000 characters, not
  only whitespace),
- writes atomically (temp file + fsync + `os.replace`),
- chmods the entry **file** to `0644` (never the output directory), so the
  grader can read it even when it runs as another user,
- reads the file back and checks it byte-for-byte.

## Run

```sh
python3 main.py
cat output/entry.txt
```

## Entry

The program writes exactly one story (see `output/entry.txt` after a run),
at most 1000 characters, in Indonesian.
