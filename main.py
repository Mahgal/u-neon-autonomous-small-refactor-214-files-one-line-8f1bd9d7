# Refactor one-liner, written to the output folder.
# Uses pathlib for the output path.
import pathlib
import os

COMMIT_LINE = (
    "chore: small refactor (214 files) — renamed one variable; "
    "the other 213 came along for emotional support."
)


def produce() -> pathlib.Path:
    assert 1 <= len(COMMIT_LINE) <= 140
    root = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    path = root / "entry.txt"
    path.write_text(COMMIT_LINE + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    produce()
