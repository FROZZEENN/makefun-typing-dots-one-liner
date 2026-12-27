"""Emit a one-line vignette about a typing indicator that never resolves.
The line is written to /output/entry.txt, falling back to ./output/ locally.
"""

import os

# Concrete leftovers (fries for two) carry the disappointment better than stating it.
LINE = "The dots vanished, so now I'm eating the fries I bought for two and rehearsing 'no worries!' like it isn't a hostage note."


def write_entry_file(destination: str, content: str) -> None:
    """Create the destination folder if needed, then store one line there."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(content + "\n")


def main() -> None:
    try:
        # Judging runs expect the result at /output/entry.txt.
        write_entry_file(os.path.join("/output", "entry.txt"), LINE)
    except OSError:
        # Local fallback: if /output cannot be created or written,
        # place the identical file in ./output/ so the run still succeeds.
        write_entry_file(os.path.join("output", "entry.txt"), LINE)


if __name__ == "__main__":
    # Running the script directly writes the vignette line once.
    main()
