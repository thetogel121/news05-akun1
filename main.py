"""Entry program for news-image-20261205: copy the finished front page.

The image is produced offline from page.html (a hand-built broadsheet) and
stored in the repository as entry.png. This program copies it byte for byte
to /output/entry.png, so repeated runs are identical by construction. It
reads nothing else and uses no network.
"""

import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
OUT = Path("/output/entry.png")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)


if __name__ == "__main__":
    main()

# Entry: THE WORLD TODAY, Saturday 5 December 2026, 30 stories.
