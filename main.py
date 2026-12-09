"""Writes a one-line description of one particular cat."""

import os

CAT = (
    "Miso, a one-eared tabby, screams at the hallway at 4:12 a.m., sleeps "
    "only on clean laundry, and has buried three houseplants and one of "
    "my socks in the same pot."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CAT + "\n")


if __name__ == "__main__":
    main()
