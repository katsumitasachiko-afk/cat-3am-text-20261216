#!/usr/bin/env python3
"""cat-3am-text-20261216 — writes the one-line 3 A.M. cat text entry.

Python 3 stdlib only. Deterministic. ASCII only.
Writes ENTRY plus a single trailing LF to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), creating the directory if needed.
"""

import os

ENTRY = "3:12 am. leaf audit done. 65 of the monstera's 68 leaves passed. three failed inspection. i ate the evidence."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("ascii") + b"\n"
    with open(path, "wb") as f:
        f.write(data)
    print("wrote {} ({} bytes incl LF, {} chars text)".format(path, len(data), len(ENTRY)))


if __name__ == "__main__":
    main()
