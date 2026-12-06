"""The 2027 Chaos Forecast Open — one-line entry.

Writes a single forecast line (at most 140 characters) to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no clock. Standard library only.
"""

import os

FORECAST = (
    "In 2027 your card declines on a £3 coffee, the barista doesn't blink, "
    "and the man behind you says, \"Join the club \u2014 mine died on Tuesday.\""
)


def main() -> None:
    # The gate refuses anything over 140 characters, so fail loudly here
    # rather than shipping an invalid line.
    if not 1 <= len(FORECAST) <= 140:
        raise ValueError(
            "forecast must be 1-140 characters, got %d" % len(FORECAST)
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
