"""Pitch the 1 kg High-Protein Pizza.

Prints a short, punchy sales pitch for a 1 kg high-protein pizza.
Stdlib only, deterministic, no network, no file reads.
"""

LINES = [
    "One kilo. Zero guilt.",
    "",
    "Meet the 1 KG High-Protein Pizza: a full kilo of crispy,",
    "cheesy, protein-packed joy -- more protein than three",
    "chicken breasts, with all the flavour of your favourite",
    "cheat meal and none of the regret.",
    "",
    "Built for lifters, devoured by everyone. One slice in and",
    "the gains finally taste like Friday night.",
    "",
    "Big. Bold. Built different. One kilo, one legend.",
]


MAX_CHARS = 600


def pitch_lines():
    """Return the pitch as a list of lines."""
    return list(LINES)


def render():
    """Render the pitch as one string, capped at MAX_CHARS."""
    text = "\n".join(line.rstrip() for line in pitch_lines())
    return text[:MAX_CHARS].rstrip()


def main():
    print(render())


if __name__ == "__main__":
    main()
