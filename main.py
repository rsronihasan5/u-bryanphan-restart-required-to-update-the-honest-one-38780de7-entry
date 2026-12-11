#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one line, at most 199 characters, to /output/entry.txt: the
brutally honest 'Restart Required to Install Updates' popup that pops up
mid-work. Deterministic, standard library only.

Chosen line (see CANDIDATES.md for the 10 candidates scored against the
judge's brief, in its stated order):
  the popup speaks in the first person and names its own cruelty — it
  scheduled the restart for the exact second of Ctrl+S, then claims the
  unsaved code, the 12 tabs and the Friday deploy as "ours now". One
  concrete scene, show-don't-tell, the punchline on the last clause.
"""

import os
import sys

ENTRY = (
    "Restart required. We've scheduled it for the exact second you press "
    "Ctrl+S. Your unsaved code, your 12 open tabs, and your Friday deploy "
    "are ours now."
)

MAX_CHARS = 199


def validate_entry(text: str) -> str | None:
    """Return an error message when the entry breaks the gate, else None."""
    if not (1 <= len(text) <= MAX_CHARS):
        return f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def clean_output_dir(out_dir: str) -> None:
    """Remove the contents of out_dir, never out_dir itself.

    The grader runs as uid 65534 and the output dir is a root-owned
    mount it cannot remove, so only entries inside it are cleared.
    Subdirectories are emptied recursively, bottom-up.
    """
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for fname in files:
                    os.remove(os.path.join(root, fname))
                for dname in dirs:
                    link = os.path.join(root, dname)
                    if os.path.islink(link):
                        os.remove(link)
                    else:
                        os.rmdir(link)
            os.rmdir(path)


def main() -> int:
    text = ENTRY
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clean_output_dir(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Re-read and verify what was actually written: byte-identical to
    # ENTRY and still inside the gate (1-199 chars, single line).
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("verification failed: entry.txt does not match ENTRY",
              file=sys.stderr)
        return 1
    error = validate_entry(written)
    if error is not None:
        print(f"verification failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
