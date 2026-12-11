import os

# The note a neglected houseplant leaves for the person who forgot
# to water it: polite on the surface, cutting underneath, one line.
# Revised: receipts in every leaf; the plant keeps books now.
LINE = (
    "Day 41 without water: I have stopped wilting for attention and "
    "started keeping receipts in every leaf."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
