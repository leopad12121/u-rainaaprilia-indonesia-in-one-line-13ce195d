#!/usr/bin/env python3
"""Indonesia in One Line.

Writes one line promoting Indonesia to the world to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 280 characters, not only white space.

The line (v2, revised): Bali's rice terraces at dawn smell of rain and
frangipani, and warung lunch costs less than your coffee back home — book
the flight, thank me from a hammock. Revision tightened the wording
("smell of" for "smell like", dropped "the" before "warung lunch") — fewer
bytes, which the tie-break rewards, with no loss of picture.
"""

import os

ENTRY = (
    "Bali's rice terraces at dawn smell of rain and frangipani, and warung "
    "lunch costs less than your coffee back home \u2014 book the flight, "
    "thank me from a hammock."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
