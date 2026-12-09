"""Emit one deadpan commit message for a suspiciously large tidy-up."""

import os


# Sharpened after the first run: absurd diff stats sell the understatement,
# "blame-alanche" gives the line a distinctive fingerprint, and the asterisk
# lets the sign-off cheerfully admit nothing while implying everything.
COMMIT_CONFESSION = (
    "refactor: tiny tidy-up (214 files, +9,214/-9,209): renamed one "
    "variable, sparked a blame-alanche; behavior unchanged* (*untested)"
)


def drop_the_receipt():
    """Write the single-line entry where the grader expects to find it."""
    landing_zone = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(landing_zone, exist_ok=True)
    receipt_path = os.path.join(landing_zone, "entry.txt")
    with open(receipt_path, "w", encoding="utf-8", newline="\n") as receipt:
        receipt.write(COMMIT_CONFESSION + "\n")


if __name__ == "__main__":
    drop_the_receipt()
