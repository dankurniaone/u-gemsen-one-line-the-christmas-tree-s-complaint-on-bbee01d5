"""Christmas tree complaint: one line, written to every output location."""

import os

LINE = "At 6:07 the kids are shaking every box under me, my bowl's been dry since Dec 18, and my star leans left over blinking lights, so water me now or I tell them which ones are socks."


def write_to(path):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except Exception:
        pass


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(".", "output", "entry.txt"))
    for path in candidates:
        write_to(path)


if __name__ == "__main__":
    main()
