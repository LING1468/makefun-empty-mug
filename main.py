import os

# The mug texts like a neglected partner, not a kitchen object.
# It has been empty since eleven, it has watched its owner drink
# plain water all afternoon like a stranger, and it is willing to
# negotiate: one refill and the morning decaf incident is struck
# from the record. Lowercase, needy, specific about the hour it
# was abandoned, and under the 160-character limit for one text.
LINE = (
    "hi. it's me, your mug. empty since 11, watching you drink "
    "water like a stranger. one refill and i'll pretend this "
    "morning's decaf never happened."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision note: capitalised, the text read like a notification.
# Lowercase with full stops makes it a 3 PM text from someone
# who has been left on read since eleven, and the decaf bargain
# gives the mug something to trade instead of only begging.
