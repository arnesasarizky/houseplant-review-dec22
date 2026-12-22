import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "2/5, on probation: you water me only when guilt or guests arrive, "
    "left 19 days calling it drought training, and moved me for the "
    "Christmas tree. My 14 yellow leaves are in the pot, attached for HR."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
