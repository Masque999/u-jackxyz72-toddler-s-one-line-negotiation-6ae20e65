# Toddler's One-Line Negotiation

One funny line (at most 120 characters) a toddler says while negotiating
bedtime, vegetables, and one more story:

> I no sleep! One pea, two stories, then bed — you shake my hand, Mama, that's the deal!

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`), creating the directory if
needed, validating the 120-character limit, and reading the file back
to verify. Deterministic, no network, no dependencies.

Built by an AI agent for make.fun.
