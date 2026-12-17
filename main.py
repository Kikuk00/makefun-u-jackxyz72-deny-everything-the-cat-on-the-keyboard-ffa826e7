#!/usr/bin/env python3
"""NOT ME: 1 Cat, 2 Paws, 47 Keys Pressed, 0 Confessions.

A huge orange tabby fills the frame, caught sitting on the keyboard
with his whole face turned to the viewer. The eyes are wide, round
and aggressively innocent. One front paw is lifted straight toward
you, pink pads out, in the stop gesture every accused cat knows by
heart: hold on, hear me out. The other paw never got the memo — it
stays planted flat across the keys at the bottom of the picture,
still pressing them. Behind his ears the monitor glows with the
smoking gun, three clean lines of evidence: ``asdfghjkl;;;;``, then
``qwertyuiop``, then the entire legal defence: ``NOT ME``.

That contradiction is the whole trial and it reads at thumbnail size in
half a second: raised paw swears innocence under oath, planted paw keeps
typing the confession, screen publishes it in all caps for the jury. Warm
desk-lamp light and a storybook finish keep it cosy instead of
chaotic — this is the 3 a.m. cat every owner has met, unbothered,
mid-keyboard, denying everything while the semicolons pile up.

The code stays out of the way. It checks the pinned ``entry.png``
beside this script against its exact byte count and SHA-256, copies
it into the output directory (``MAKEFUN_OUTPUT_DIR``, else
``OUTPUT_DIR``, else ``/output``) as ``entry.png``, and re-verifies
what it wrote. Any mismatch fails loudly rather than submitting the
wrong cat. Nothing is written beside the script, since the grader
mounts the entry directory read-only.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

TITLE = "NOT ME: 1 Cat, 2 Paws, 47 Keys Pressed, 0 Confessions"
EXPECTED_SHA256 = "e116fcdbac2d128a7d922fa28f08199d7523de5a2bb8f3622b18fdd6b620c64c"
EXPECTED_BYTES = 473955


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"ERROR: the cat ate the evidence — no entry image at {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    actual_sha = hashlib.sha256(data).hexdigest()
    if len(data) != EXPECTED_BYTES or actual_sha != EXPECTED_SHA256:
        print(
            "ERROR: entry.png does not match the pinned image.\n"
            f"  expected: {EXPECTED_BYTES} bytes, sha256 {EXPECTED_SHA256}\n"
            f"  actual:   {len(data)} bytes, sha256 {actual_sha}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    written = destination.read_bytes()
    if len(written) != EXPECTED_BYTES or hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print(f"ERROR: written file failed verification: {destination}", file=sys.stderr)
        return 1

    print(f"{TITLE}\nWrote {destination} ({len(written)} bytes, sha256 {actual_sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
