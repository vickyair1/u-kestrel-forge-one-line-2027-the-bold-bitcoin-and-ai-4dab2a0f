#!/usr/bin/env python3
"""Emit the 2027 Bitcoin/AI forecast line for make.fun program/v1."""

import os
import sys
from pathlib import Path

ENTRY = (
    "In 2027, an AI will publish a secp256k1 shortcut; Bitcoin will activate "
    "post-quantum addresses within 90 days, and BTC will still close above $300,000."
)


def target_path(argv):
    if "--output" in argv:
        return Path(argv[argv.index("--output") + 1])
    return Path("/output/entry.txt")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    text = ENTRY
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry length {len(text)} outside 1..180")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    payload = text.encode("utf-8")
    payload.decode("utf-8")
    out = target_path(argv)
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically: stage beside the target, fsync, then rename over it,
    # so a grader never reads a torn or half-flushed entry file.
    staging = out.with_name(out.name + ".tmp")
    with open(staging, "wb") as fh:
        fh.write(payload)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(staging, out)
    if out.read_bytes() != payload:
        raise SystemExit("readback mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
