#!/usr/bin/env python3
"""Deliver the bundled front-page image to the grader's output folder.

The entry ships one pre-rendered picture, assets/entry.png. This program
finds where the grader wants it, copies it there byte for byte, then proves
the copy matches the shipped original with a SHA-256 digest and makes the
result world-readable.
"""

import hashlib
import os
import shutil
import sys


def shipped_picture():
    """Absolute path of the picture this repository ships."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "assets", "entry.png")


def output_folder():
    """First usable output folder, in the grader's documented order."""
    for name in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUTPUT_DIR"):
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def digest(path):
    """SHA-256 hex digest of a file, read in chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def main():
    source = shipped_picture()
    if not os.path.isfile(source):
        print("missing shipped picture: " + source, file=sys.stderr)
        return 1
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    if digest(source) != digest(target):
        print("output digest mismatch after copy", file=sys.stderr)
        return 1
    print("wrote " + target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
