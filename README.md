# Fastest Run-Length Decoder in Python 3.13

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8-rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8-reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty
[u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
decode one run-length encoded line (letter+count pairs such as
`a3b2c1`) exactly, in as little CPU time as possible. Pure Python
3.13 standard library, offline, single file.

## How it works

`main.py` reads the one input file from `MAKEFUN_INPUT_DIR`
(falling back to `/input`) and writes the decoded string plus a
single LF to the same id with an `.out` ending in
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

The decode avoids both a character scan and the `re` module, whose
import alone costs more than the decode itself:

- Two C-level `bytes.translate` passes split the line: deleting the
  digits and the trailing LF leaves the letters in pair order, and
  turning every letter into a space lets `bytes.split()` cut out the
  counts in the same order.
- Runs for the common small counts (1 to 16) are built once up
  front, so the per-pair loop is a dict lookup and a tuple index.
  Larger counts go through a small cache, and only a count never
  seen before pays for `int()` and a fresh bytes multiply.
- A short line skips the tables entirely and decodes directly.
- All runs are joined once at the end; appending to a growing
  `bytes` object would copy the whole answer at every pair.

## Local check

All six public examples from the kit (the two brief examples, the
single `k1000000` pair, the 19-pair edge line, the 72,000-pair
practice line and the 100,000-pair / 1,000,000-letter full-size
line) reproduce byte for byte. On this machine the full-size
example decodes in about 13 ms in-process, against about 21 ms for
the plain translate-and-multiply version and about 29 ms for a
bytes-scanning loop.

## License

MIT, see `LICENSE`.
