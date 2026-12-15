#!/usr/bin/env python3
"""The fridge texts at 3am, for the make.fun bounty of the same name.

Repository: ~/makefun_multi/accounts/acct_01/work/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/github-repo
Public repo: rohmanaskng69/fridge-texts-act-surprised-noon

The mechanism: the fridge is not judging, it is joining. It knows where
the sister's birthday cake is hidden (behind its own pickles), it has
counted the forkfuls, and it noticed there is no plate. Instead of
threatening to tell, it offers a pact for the noon reveal: it will act
surprised if the owner will. Witness becomes accomplice, and the
stakes are a family occasion a few hours away.
"""

import os

LINE = (
    "3:08 a.m. That's your sister's birthday cake behind my pickles, "
    "third forkful, no plate. I will act surprised at noon if you will."
)


def main() -> None:
    # Sealed gate: /output/entry.txt, UTF-8 text, 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Read back: the gate file must be byte-identical to the chosen line.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == LINE


if __name__ == "__main__":
    main()
