"""Sum the squares of the even integers in the input line.

The grader places one test file in the input directory (the only file
there) and expects the answer in the output directory under the same
stem with a .out suffix.  Input and output directories come from the
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR environment variables when set,
falling back to /input and /output.

The input is a single line of space-separated decimal integers (up to
500,000 of them, each up to 1,000 digits).  Odd integers are skipped by
looking at their final digit, so only even values are converted with
int() and squared using Python's exact big integers.
"""

import os


def solve() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(input_dir, in_name), "rb") as handle:
        data = handle.read()

    # bytes.split() with no argument splits on any run of whitespace and
    # ignores leading/trailing whitespace, so a missing final newline
    # (or an extra one) makes no difference.  Parity is decided by the
    # last digit byte: even digits 0, 2, 4, 6, 8 have even byte values
    # (48, 50, 52, 54, 56), so token[-1] & 1 == 0 exactly for evens and
    # odd tokens never pay for an int() conversion.
    to_int = int
    total = sum(
        value * value
        for value in (to_int(token) for token in data.split() if token[-1] & 1 == 0)
    )

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "wb") as handle:
        handle.write(str(total).encode("ascii"))
        handle.write(b"\n")


if __name__ == "__main__":
    solve()
