#!/usr/bin/env python3
"""Write the entry text (a Node CSV-dedupe program) to /output/entry.txt.
Revision: single pass, one Set, first occurrence order kept.

The judged artifact is the program itself, at most 1000 characters.
Design: correctness first (header once, exact whole-line duplicates
removed keeping first occurrence and order, one trailing empty line
ignored, every output line newline-terminated), then speed (one pass,
one Set, no CSV parsing, one join) and leanness (no dependencies).
"""

import os
from pathlib import Path

PROGRAM = """// main.mjs - CSV dedupe: one pass, one Set, no parsing.
// Reads /input/<id>.in, writes /output/<id>.out (argv overrides).
import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
const jobs=process.argv[2]?[[process.argv[2],process.argv[3]]]
 :readdirSync('/input').filter(f=>f.endsWith('.in')).sort()
  .map(f=>[`/input/${f}`,`/output/${f.slice(0,-3)}.out`]);
for(const [src,dst] of jobs){
 const lines=readFileSync(src,'utf8').split('\\n');
 if(lines.at(-1)==='')lines.pop(); // ignore one trailing empty line
 const seen=new Set(),out=[];
 for(const raw of lines){
  const row=raw.endsWith('\\r')?raw.slice(0,-1):raw; // CRLF -> LF
  // First row is the header: it seeds the set, so it prints exactly
  // once. Later rows are exact whole-line matches; first copy wins,
  // original order is kept.
  if(!seen.has(row)){seen.add(row);out.push(row);}
 }
 mkdirSync(dst.slice(0,dst.lastIndexOf('/')),{recursive:true});
 writeFileSync(dst,out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    text = PROGRAM.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1..1000"
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        destination = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        destination = Path("/output")
    else:
        destination = Path(__file__).resolve().parent / "output"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
