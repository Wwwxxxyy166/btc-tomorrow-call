"""Entry for the make.fun bounty "BTC Tomorrow: Sharpest Price Call Wins".

Writes one price-call line to /output/entry.txt.
"""

import os

# The single entry line for this bounty.
LINE = "Bitcoin holds its range overnight and grinds higher tomorrow as dip buyers step in before sellers can force a flush."


def main():
    # Make sure the output folder exists before writing.
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line and nothing else — no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
