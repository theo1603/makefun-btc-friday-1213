#!/usr/bin/env python3
"""Write one Bitcoin price call for Friday 2026-12-18 to entry.txt.

Stdlib only, no network, deterministic: the same line every run.
Writes to /output/entry.txt, falling back to ./output/entry.txt when
/output is not writable, then verifies the file byte-for-byte.
"""

from pathlib import Path

# One number, one reason. Grounded 2026-12-13 with BTC near $47,800:
# ETF flows just turned positive after a six-week outflow streak while
# futures positioning stayed net short, so covering can lift price
# before any fresh spot demand has to show up.
LINE = (
    "BTC: $49,200 on Friday, Dec 18 \u2014 ETF money just returned after "
    "six weeks of outflows into a net-short futures market: squeeze fuel."
)
MAX_CHARS = 160


def validate(line: str) -> bytes:
    """Return the exact payload bytes, or raise if the line breaks spec."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    return (line + "\n").encode("utf-8")


def write_entry(payload: bytes) -> Path:
    """Write payload to /output, or ./output if /output is unwritable."""
    for directory in (Path("/output"), Path("./output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_bytes(payload)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    payload = validate(LINE)
    target = write_entry(payload)
    if target.read_bytes() != payload:
        raise OSError(f"readback mismatch: {target} differs from payload")
    print(LINE)


if __name__ == "__main__":
    main()
