import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_line():
    """Read the entry line and validate the sealed gate before anything is written.

    Gate: UTF-8 text of 1 to 200 characters, not only white space, one line.
    Fail fast with exit 1 and a clear message; write no output file on failure.
    """
    with open(os.path.join(HERE, "line.txt"), "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("gate: line.txt is not valid UTF-8", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(f"gate: entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry is only white space", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    return raw


def main():
    data = load_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    # Round-trip verification: re-read what was written and confirm it is
    # byte-identical to the sealed input. A silent truncation or encoding
    # slip would otherwise ship an entry that no longer matches line.txt.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("verify: entry.txt does not match line.txt byte-for-byte", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
