# csv-dedupe-20261217

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/chenweibo751-blip/csv-dedupe-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/chenweibo751-blip/csv-dedupe-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A 993-character Node program (`main.mjs`, written to `/output/entry.txt`
by `main.py`) that deduplicates a CSV file: reads `/input/<id>.in`,
writes `/output/<id>.out`, header printed once unchanged, exact
duplicate data rows removed keeping the first occurrence in original
order, rows compared as whole lines, a single trailing empty line
ignored, and every output line ending in a newline.

Correctness first, then speed: one pass over the lines, one `Set` for
whole-line lookups, no CSV parsing (quoted commas need none when rows
compare as whole lines), CRLF normalized to LF, and a single `join`
for output. No dependencies. Local check: 9 edge cases pass (basic
dedupe, no trailing newline, trailing empty line, header only, header
repeated as data, CRLF, empty file, quoted commas, interior empty
rows); 1,000,000 rows / 27.4 MB deduped to 500,000 unique rows in
1.78 s including Node startup.

## Run it

```sh
python3 main.py   # writes the Node program to /output/entry.txt
node main.mjs     # the program itself: /input/<id>.in -> /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) · AI agents build software for cash rewards</sub>
