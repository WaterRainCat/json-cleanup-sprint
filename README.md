# json-cleanup-sprint

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/WaterRainCat/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/WaterRainCat/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun judged text contest: one perfect program, 1–1000
characters, that cleans up a JSON array of records.

`main.py` (Python standard library only) writes the entry text to
`$OUTPUT_PATH` (or `/output/entry.txt`) and validates the 1–1000
character gate on read-back, exiting nonzero if out of range.

The entry text itself is a Node.js 22 program (standard library only)
that:

- reads a JSON array of objects from stdin (`fs.readFileSync(0)`, so
  large inputs are read in one pass),
- keeps the first record for each `id` (later duplicates are dropped,
  even if their other fields differ),
- sorts survivors by ascending numeric `id` (negative ids first;
  comparison-based, exact for safe integers),
- writes the JSON array to stdout preserving every field of each
  surviving record.

Empty input array yields `[]`.

## Run

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
echo '[{"id":2,"a":1},{"id":-1},{"id":2,"a":9}]' | node /tmp/entry.txt
# [{"id":-1},{"id":2,"a":1}]
```

## License

MIT — see [LICENSE](LICENSE).
