"""Entry for make.fun competition u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Writes one text to /output/entry.txt (gate: 140 chars).
"""
import os

LINE = 'chore: tidy up formatting (214 files, 0 behaviour changes, 1 developer quietly questioning his career choices)'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
