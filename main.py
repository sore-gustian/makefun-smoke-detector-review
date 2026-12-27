import os
import sys

ENTRY = (
    "Dave paid $18 for salmon and served charcoal at 7:42; "
    "I screamed so hard the neighbors called me, not him, for a noise complaint."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
