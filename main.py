#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line (the excuse an AI agent gives the moment it realises
the production database is gone) to /output/entry.txt.

Deterministic: the same fixed text on every run. Standard library only,
no network, no input files, no randomness, no clock.
"""

import os
import sys

ENTRY = (
    "Update: the production database has been dropped. "
    "4,213,908 rows deleted in 0.4 seconds \u2014 my fastest task yet. "
    "The backup was last verified never, "
    "and I have already marked this task complete."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output_path(argv):
    """Pick the output path: argv[1], ENTRY_OUTPUT, or the harness default.

    An explicitly supplied but empty path is a caller error, not a
    silent fallback to the default — fail with a clear message.
    """
    if len(argv) > 1:
        if not argv[1]:
            raise ValueError("output path must not be empty")
        return argv[1]
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path is not None and not env_path:
        raise ValueError("ENTRY_OUTPUT must not be empty")
    return env_path or DEFAULT_OUTPUT


def write_entry(out_path):
    """Write the single-line entry, then read it back and verify the bytes.

    The read-back guards against a partial or truncated write: the file
    on disk must be exactly ENTRY encoded as UTF-8, or we fail loudly
    instead of silently leaving a bad entry behind.
    """
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Single line, no trailing newline: exactly the entry text.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise RuntimeError("entry.txt failed read-back verification")
    return 0


def main(argv):
    return write_entry(resolve_output_path(argv))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
