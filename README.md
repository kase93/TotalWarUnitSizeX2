# TotalWarUnitSizeX2

A one-shot Python script that doubles unit sizes and formation depth in a Total War
`export_descr_unit.txt` (Medieval II / REX / M2EX data files).

**Game:** Medieval II: Total War data files

## What it does

`unidadesX2.py` parses the EDU file block by block (a block starts at each `type` line) and
rewrites two fields:

| Field | Transformation |
| --- | --- |
| `soldier <model>, <count>, <extras>, <mass>` | `<count>` doubled, capped at 240 (the engine limit noted in the script) |
| `formation <...>, <rows>, <formations>` | the 5th value (default depth in rows) doubled |

Units whose `category` is `ship` or `siege`, and any unit declaring an `engine` line, are copied
through untouched: doubling their crew only produces stacking bugs.

Input and output default to `export_descr_unit.txt` → `export_descr_unit_mod.txt`, both as
`latin-1` to preserve the original encoding.

## Notes

- Always back up the original file; the script writes a new file and never edits in place.
- Units already at or above 240 soldiers will not grow.
- Comments and console output are in Spanish.

## Installation

This is a one-shot script, not a drop-in mod. Back up the file first:

```bash
cp export_descr_unit.txt export_descr_unit.txt.bak
python unidadesX2.py          # export_descr_unit.txt -> export_descr_unit_mod.txt
mv export_descr_unit_mod.txt export_descr_unit.txt
```

The script reads and writes `latin-1`, so it expects the original (non-UTF-8) EDU file.

## License

Released under the MIT License (see `LICENSE`). Game assets, the game's own files and trademarks
remain the property of their respective owners; only the changes made here are MIT.
