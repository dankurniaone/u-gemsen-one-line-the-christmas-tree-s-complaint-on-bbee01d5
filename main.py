import os

LINE = (
    "At 6:07 this morning Dad filmed my 300 lights blinking in Morse "
    "code, UNPLUG ME, and captioned it, "
    "'The tree's doing the fun pattern again.'"
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
