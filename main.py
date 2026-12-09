"""Small Refactor, 214 Files, One Line. Writes one entry line to /output/entry.txt."""
import os
LINE = 'chore: small refactor (214 files) — renamed one variable; the other 213 came along for emotional support.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
