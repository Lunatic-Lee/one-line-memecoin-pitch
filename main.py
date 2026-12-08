"""One-Line Memecoin Pitch: $ONEPAGE.

Writes a single memecoin pitch line to /output/entry.txt.
The pitch is a deadpan whitepaper gag: the coin's entire
documentation fits on one page, and the audit is a 214-page
PDF that says nothing at all.
"""

import os

ENTRY = (
    "$ONEPAGE: Whitepaper: one screenshot. Roadmap: one sentence. "
    "Audit: a 214-page PDF that just says 'looks fine to me' "
    "\u2014 holders get the PDF."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
