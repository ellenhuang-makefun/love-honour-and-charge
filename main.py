import os
import sys

PARTS = [
    "Dave, ",
    "I'm at 1% ",
    "and your wedding vows ",
    "live only on me. ",
    "Two minutes. ",
    '"I promise to love you, ',
    "honour you, ",
    "and charge",
    "—\"",
]

ENTRY = "".join(PARTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
