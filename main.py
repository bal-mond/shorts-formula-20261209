"""Best AI Shorts Formula entry: writes one 280-char-max formula to entry.txt.

Stdlib only, no network, no file reads at runtime.
"""

import os

ENTRY = (
    "0-2s alarm 06:00 CU, VO:'I slept,AI farmed.' Loop:lost it all? "
    "CAP word-by-word Anton 64pt low, yellow=money. "
    "2-8 bal moved; RH8-20 02:00/03:30/05:00 1 line ea; RH20-25 1 fail; "
    "25-30 bal now+tmrw Q. "
    "Runway 9:16, 11Labs 1x, CapCut, 1080p30. "
    "Next: same frame/font/beats, new night."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
