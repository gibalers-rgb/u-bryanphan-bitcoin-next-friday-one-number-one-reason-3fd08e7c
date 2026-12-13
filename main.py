"""Bitcoin Next Friday: One Number, One Reason.

Entry for the make.fun bounty of the same name. The whole deliverable is
one line (1-160 characters) written to /output/entry.txt: a single price
call for next Friday plus the one reason behind it.

Context when the call was made (2026-12-13): BTCUSDT spot on Binance was
$47,657.25, up 1.456% over 24h, with a 24h range of $46,964-$48,288
(CoinGecko showed $47,641). Next Friday is Friday, December 18, 2026.

The call is $48,150 -- deliberately just below that $48,288 weekend
high rather than a breakout number. The reasoning: quarterly options
expiry that Friday tends to pin price near heavy strike/hedging levels,
and in thin pre-holiday liquidity short covering can lift Bitcoin
toward the high without quite clearing it. One number, one reason.
"""

import os
import sys

# The final line, verbatim. Kept as joined fragments only so the source
# stays readable; the joined string is the entry and must not drift.
LINE = (
    "$48,150 on Friday, December 18: quarterly options-expiry hedging "
    "should pin Bitcoin just below its weekend high as shorts cover "
    "into thin liquidity."
)

MIN_LEN = 1
MAX_LEN = 160


def validate(line: str) -> str:
    """Fail loudly instead of shipping an out-of-spec entry."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry is {len(line)} characters; must be {MIN_LEN}-{MAX_LEN}"
        )
    return line


def candidate_dirs():
    """Preferred output dir first, then safe local fallbacks.

    The judging harness expects /output/entry.txt. When running locally
    without permission to create /output, fall back to ./output next to
    the working directory, and finally next to this script, so a local
    test run never crashes just because of where it was launched from.
    """
    yield "/output"
    yield os.path.join(os.getcwd(), "output")
    yield os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def write_entry(line: str) -> str:
    """Write the line to the first usable output dir; return its path.

    Writes to a temp file in the same directory and renames it into
    place, so a reader never sees a half-written entry.txt.
    """
    last_error = None
    for out_dir in candidate_dirs():
        try:
            os.makedirs(out_dir, exist_ok=True)
            tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
            final_path = os.path.join(out_dir, "entry.txt")
            with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            os.replace(tmp_path, final_path)
            return final_path
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    line = validate(LINE)
    path = write_entry(line)
    print(line)
    print(f"({len(line)} characters, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
