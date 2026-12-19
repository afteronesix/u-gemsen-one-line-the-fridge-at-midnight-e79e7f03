"""Write the fridge-at-midnight one-liner to entry.txt."""

import os

LINE = (
    "The fridge light at midnight is the only spotlight that has ever "
    "believed in me, and I still showed up in my underwear eating shredded cheese."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
