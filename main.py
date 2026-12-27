"""Emit a one-line vignette about a typing indicator that never resolves.
The line is written to /output/entry.txt, falling back to ./output/ locally.
"""

import os

# Concrete leftovers (fries for two) carry the disappointment better than stating it.
LINE = "The dots vanished, so now I'm eating the fries I bought for two and rehearsing 'no worries!' like it isn't a hostage note."


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
