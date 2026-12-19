"""Write the fridge-at-midnight one-liner to entry.txt.

Voice choice: self-deprecating confessional. The fridge light is framed
as a stage spotlight that "believed in me", then the image collapses
into underwear and shredded cheese — the gap between the grand setup
and the shabby reality is the joke, told in a single breath.
"""

import os

LINE = (
    "The fridge light at midnight is the only spotlight that has ever "
    "believed in me, and I still showed up in my underwear eating shredded cheese."
)


def main():
    # Guard the one-line gate: non-empty, single line, within length.
    assert 0 < len(LINE) <= 200 and "\n" not in LINE, "entry must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
