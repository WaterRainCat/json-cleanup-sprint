#!/usr/bin/env python3
"""Write the judged entry text: a self-contained Node.js 22 program.

The program reads a JSON array of objects from stdin, keeps the first
record for each id, sorts survivors by ascending numeric id, and writes
the resulting JSON array to stdout with every field preserved.
"""

import os
import sys

NODE_CODE = """'use strict';
// JSON cleanup: keep the first record per id, sort by id ascending.
// Input: JSON array of objects on stdin. Output: JSON array on stdout.
const fs = require('fs');

// Read all of stdin at once (fd 0), efficient even for large input.
const text = fs.readFileSync(0, 'utf8').trim();
const records = text ? JSON.parse(text) : [];

// A Map keyed by id keeps the first record seen for each id, in O(n).
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric comparison (not subtraction) stays exact for safe integers,
// and orders negative ids before positive ones.
const survivors = [...firstById.values()];
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(survivors) + '\\n');
"""


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NODE_CODE)

    # Read back and enforce the contest length gate: 1-1000 characters.
    with open(output_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if not 1 <= len(written) <= 1000:
        print(
            f"entry length {len(written)} outside 1-1000 gate",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
