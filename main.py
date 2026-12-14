import os
from pathlib import Path

_PARTS = (
    "Three percent: I warned you at twenty, so naturally you turned",
    "my flashlight on to hunt for the charger under the couch.",
)
LINE = " ".join(_PARTS)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path.cwd()


def write_entry(directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    return target


if __name__ == "__main__":
    write_entry(output_dir())
