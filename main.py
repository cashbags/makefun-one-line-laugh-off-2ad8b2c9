"""One-Line Laugh-Off entry for make.fun.

Writes one fixed line to /output/entry.txt: a car gets a parking ticket
while it is being towed, and the tow-truck driver nods like both of them
have been robbed. The program takes no input, reads no clock and has no
branches, so every run produces byte-identical output.

Verified replay: /output/entry.txt sha256
4678725caa83f80f971d7403c7e67b8249b6adde0921e0d2354272064da16115 (113 bytes),
identical across two local runs before this comment was added.
"""

import os

LINE = ("My car got a parking ticket while it was being towed, and the "
        "tow-truck driver nodded like we'd both been robbed.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
