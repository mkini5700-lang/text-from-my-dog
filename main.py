#!/usr/bin/env python3
"""Write one dog text message to entry.txt in the output directory.

The line won an internal blind tournament (see TOURNAMENT.md) and was
then revised: "home" and "buried treasure" sharpen the absurd image of
the owner carrying the bag, and the capitalised "ONE" lands the dog's
grievance before the deadpan closing demand.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "You carry my poop home in a little bag like buried treasure, then "
    "won't let me smell ONE fence post. Explain the system."
)

# Gate: UTF-8 text of 1 to 160 characters, not only white space.
assert 1 <= len(ENTRY) <= 160
assert ENTRY.strip() == ENTRY


def main() -> None:
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as tmp:
            tmp.write(ENTRY.encode("utf-8"))
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
