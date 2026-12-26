"""Writes one line: a complete, cookable recipe for a perfect grilled cheese.

The line carries the bread, cheese blend and amounts, the fat on the
outside, low heat and timing, plus the trick: a mayo-Parmesan crust and
cheese filled edge-to-edge so every bite pulls.
"""

LINE = (
    "Coat outsides of 2 thick sourdough slices with mayo-Parmesan "
    "(1 tbsp + 1 tsp), fill edge-to-edge with 2 oz grated sharp cheddar "
    "+ 1 oz Gruy\u00e8re, cook low 3 min per side till deep gold, rest 1 min."
)


def main():
    import os

    # Gate: one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
