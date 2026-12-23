import os

# Fastest run-length decoder: one line of letter+count pairs in,
# the decoded letters out, with as little CPU time as possible.
#
# The split is done by two C-level bytes translations instead of a
# Python scan or a regular expression (importing re costs more than
# the whole decode): deleting the digits and the trailing LF leaves
# the letters in pair order, and turning every letter into a space
# lets bytes.split() cut out the counts in the same order.
#
# Runs for the common small counts (1 to 16, which cover the bulk of
# every distribution in the brief) are built once up front, so the
# per-pair loop is a dict lookup and a tuple index. Larger counts go
# through a small cache, since they repeat too, and only a count
# never seen before pays for int() and a fresh bytes multiply.
# Everything is joined once at the end; appending runs to a growing
# bytes object would copy the whole answer at every pair.

LETTERS = b"abcdefghijklmnopqrstuvwxyz"
SINGLES = tuple(bytes([code]) for code in range(97, 123))
TO_SPACE = bytes.maketrans(LETTERS, b" " * 26)
DIGITS_AND_LF = b"0123456789\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(input_dir + "/" + name, "rb") as handle:
        data = handle.read()

    letters = data.translate(None, DIGITS_AND_LF)
    counts = data.translate(TO_SPACE).split()

    # A short line never earns back the cost of building the run
    # tables below, so decode it straight away. One of the tests is
    # a single pair with a seven-digit count.
    if len(counts) < 64:
        parts = [
            SINGLES[letter - 97] * int(count)
            for letter, count in zip(letters, counts)
        ]
        parts.append(b"\n")
        write_answer(output_dir, name, parts)
        return

    small = {
        str(value).encode(): tuple(single * value for single in SINGLES)
        for value in range(1, 17)
    }
    small_get = small.get
    cache = {}
    cache_get = cache.get
    parts = []
    append = parts.append
    for letter, count in zip(letters, counts):
        runs = small_get(count)
        if runs is not None:
            append(runs[letter - 97])
            continue
        key = (letter, count)
        run = cache_get(key)
        if run is None:
            run = SINGLES[letter - 97] * int(count)
            cache[key] = run
        append(run)
    append(b"\n")
    write_answer(output_dir, name, parts)


def write_answer(output_dir, name, parts):
    # The answer file carries the input's id with an .out ending.
    if name.endswith(".in"):
        name = name[:-2] + "out"
    else:
        name = name + ".out"
    with open(output_dir + "/" + name, "wb") as handle:
        handle.write(b"".join(parts))


main()
