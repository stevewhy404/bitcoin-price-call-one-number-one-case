#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one short forecast to $OUTPUT_DIR/entry.txt: a specific BTC/USD
price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus one to two
sentences of reasoning. Deterministic, Python standard library only,
no network access.
"""

import os

ENTRY = (
    "BTC/USD $54,200 at 21:00 WIB, 5 Dec 2026. After the quantum-warning "
    "crash to $50,990, RSI 19 deeply oversold and $51,176 support held; "
    "a bounce toward $54,759 is the base case, "
    "capped by $1.39B ETF outflows. "
    "Payrolls 21:30 WIB today are the swing factor; below $50,700 voids it."
)


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
