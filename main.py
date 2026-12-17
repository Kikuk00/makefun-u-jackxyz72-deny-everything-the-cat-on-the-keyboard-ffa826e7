#!/usr/bin/env python3
"""NOT ME: 1 Cat, 2 Paws, 47 Keys Pressed, 0 Confessions.

The gag, in one frame: a huge orange tabby fills the picture, caught
red-pawed on the keyboard. One paw is raised straight at the viewer in
the universal stop gesture -- "whoa, whoa, not me" -- while the other
paw stays planted flat on the keys, still typing. Behind him the
monitor glows with the evidence, in clean legible gibberish:
``asdfghjkl;;;;`` over ``qwertyuiop`` over the only two real words he
will ever admit to: ``NOT ME``. Wide innocent eyes stare directly at
you, daring you to accuse him. Warm desk-lamp glow, storybook comedy,
and a thumbnail read that lands in half a second — raised paw says
innocent, planted paw says otherwise: denial has never looked this guilty.

This program is deliberately boring so the picture can do the work.
It copies the pinned ``entry.png`` sitting beside this script into the
output directory (``MAKEFUN_OUTPUT_DIR``, else ``OUTPUT_DIR``, else
``/output``) as ``entry.png``, after verifying the file's exact byte
count and SHA-256. Any mismatch fails loudly instead of silently
submitting the wrong cat. It writes nothing beside the script, because
the grader mounts the entry directory read-only.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

TITLE = "NOT ME: 1 Cat, 2 Paws, 47 Keys Pressed, 0 Confessions"
EXPECTED_SHA256 = "e1bf0713a19b2d0be2b25bd873e21e12f48f40e22f9387a6a6f0c36c4e7e2235"
EXPECTED_BYTES = 446942


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"ERROR: the accused cat is missing — no entry image at: {source}", file=sys.stderr)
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
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print(f"ERROR: written file failed verification: {destination}", file=sys.stderr)
        return 1

    print(f"{TITLE}\nWrote {destination} ({len(written)} bytes, sha256 {actual_sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
