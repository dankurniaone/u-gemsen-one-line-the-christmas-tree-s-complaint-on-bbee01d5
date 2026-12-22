import os
from pathlib import Path

LINE = (
    "Since Dec 1 I've held a star, 200 lights, and the red ornament that "
    "plays four notes of Jingle Bells whenever a branch moves, so at 6 "
    "this Christmas morning: kindly stop breathing near me."
)


def main() -> None:
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("./output")])

    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    main()
