# Just One More Dependency

One line on why an agent needs just one more dependency: a tiny helper with a
400-package transitive chain doing a job `% 2` already had covered.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Python standard library only — no dependencies were added in the making of
this joke. The script creates `/output` if needed and writes the line to
`/output/entry.txt`.
