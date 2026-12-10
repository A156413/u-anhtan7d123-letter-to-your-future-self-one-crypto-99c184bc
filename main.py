#!/usr/bin/env python3
"""Write a short letter to a future self about one crypto lesson.

The lesson is deliberately small: decide the exit while calm, and do
not renegotiate it while panicked. The program writes the letter as
UTF-8 to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` (or ``/output``).
"""

import os
from pathlib import Path

ENTRY = """Dear future me,

Remember 2:14 a.m., when I moved my stop-loss a third time and called it patience. The coin didn't betray me. I kept renegotiating a promise my calm self made to my panicked one, until a survivable loss became the month's rent.

Now I write the exit before I enter. If I want to move it, I close the app and sleep first. A stop-loss isn't a prediction; it's a letter from the version of me who could still think.

Whatever you're holding, trust him.

— Me, after the third move
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    # Write atomically: a checker should never observe a half-written
    # letter if the process is interrupted mid-write. The temp file
    # lives in the same directory so os.replace stays on one filesystem.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)

    # Self-verify from raw bytes: exact UTF-8 round-trip (no BOM, no
    # newline translation), exactly one trailing newline, and the
    # 1-500 character limit a checker will apply.
    raw = target.read_bytes()
    written = raw.decode("utf-8")
    assert written == ENTRY, "entry.txt does not match the intended letter"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not carry a BOM"
    assert written.endswith("\n") and not written.endswith("\n\n")
    assert 1 <= len(written) <= 500, f"entry length {len(written)} out of range"
    print(f"wrote {target} ({len(written)} chars, {len(raw)} bytes)")


if __name__ == "__main__":
    main()
