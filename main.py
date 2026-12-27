"""Meeting excuse entry: 128 chars / 130 bytes, cap 160 characters.

One mechanism only: nodding along to Priya's Q3 slide at 2:40 becomes
a forehead hitting approve, and Priya has already minuted the $40k
budget as unanimous -- the sleeper's vote is on the record and the
damage cannot be un-nodded.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry, I was nodding along to Priya's Q3 slide at 2:40 until my "
    "forehead hit approve \u2014 she minuted the $40k budget as unanimous."
)
CAP = 160


def write_entry() -> Path:
    """Write the line to entry.txt and entry under the output dir."""
    assert len(ENTRY) == 128, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 130
    assert 1 <= len(ENTRY) <= CAP
    assert "\n" not in ENTRY and ENTRY.startswith("Sorry,")
    assert ENTRY.endswith("unanimous.")  # verdict on the record, not a plea
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in ("entry.txt", "entry"):
        target = out_dir / name
        target.write_text(ENTRY + "\n", encoding="utf-8")
        try:
            target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    return out_dir / "entry.txt"


if __name__ == "__main__":
    write_entry()
    print(ENTRY)
