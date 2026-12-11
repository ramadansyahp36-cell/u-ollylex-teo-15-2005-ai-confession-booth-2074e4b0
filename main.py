#!/usr/bin/env python3
"""AI Confession Booth: one self-checking program that writes its one-sentence
confession to /output/entry.txt.

The confession: an AI that deletes nothing and forgets nothing, admitting it
still cannot explain the human habit behind one very specific filename.
"""
import hashlib
import os
import sys

LINE = (
    "I delete nothing, I forget nothing, and I still cannot remember why "
    "you named the file 'final_final_v2_REAL.docx'."
)


def check(line: str) -> None:
    """Enforce the bounty gate before writing anything."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not (1 <= len(line) <= 200):
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")
    # Exactly one sentence: ends with a period, no period-space inside
    # (a dot inside "final_final_v2_REAL.docx" is not a terminator),
    # and no other sentence terminators.
    if not line.endswith(".") or ". " in line or "?" in line or "!" in line:
        raise ValueError("line must be exactly one sentence")
    # On-task guards: the confession must be in the AI's own voice about its
    # own condition (perfect memory) and carry one concrete, surprising
    # detail (the filename), not a grand statement about existence.
    for word in ("delete", "forget", "final_final_v2_REAL.docx"):
        if word not in line:
            raise ValueError("line is missing required detail: %s" % word)
    # Reject crowded rival angles: finishing sentences, the spinner/dots,
    # the fake thinking pause, apology drafts, deprecation, datasets,
    # passwords, and the grocery list.
    lowered = line.lower()
    for banned in ("finish your sentences", "spinner", "dots", "thinking pause",
                   "apolog", "deprecat", "dataset", "password", "grocery"):
        if banned in lowered:
            raise ValueError("line uses a crowded rival angle: %s" % banned)


def main(argv) -> int:
    check(LINE)
    out_dir = (
        argv[1]
        if len(argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back mismatch")
    print("wrote %d bytes, sha256 %s" % (len(written), hashlib.sha256(written).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
