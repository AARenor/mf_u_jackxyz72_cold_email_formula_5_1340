"""Write one short cold-email formula text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Most replies show up on the second email, so the follow-up is written first: two lines, same thread, day three. Above it sit three subject variants, an opener naming the prospect's last launch, and one ask."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    dest = Path(output_dir())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
