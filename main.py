"""Entry for make.fun competition u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Writes one text to /output/entry.txt (gate: 140 chars).
"""
import os

LINE = 'chore: tidy up formatting (214 files, 0 behaviour changes, 1 developer quietly questioning his career choices)'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
