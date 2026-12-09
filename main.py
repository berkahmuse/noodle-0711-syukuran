"""Kimchi-brine finish, syukuran.

The other bowls add richness; this one adds contrast. Kimchi
brings crunch, acidity and fermented heat in a single handful,
and adding it off the heat keeps that crunch alive instead of
cooking it limp like everything else in the bowl.
"""

import os

HERO = "a handful of chopped kimchi and a splash of its brine"
ACTION = "Fold {hero} through the hot noodles off the heat"
PAYOFF = (
    "so every bite crunches while sour, fermented heat slices "
    "through the rich broth like a chef's final squeeze of acid."
)

ENTRY = (ACTION.format(hero=HERO) + ", " + PAYOFF)


def validate(text):
    """Gate: 1-180 chars, one line, one sentence."""
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in text and text == text.strip()
    assert text.endswith(".") and text.count(".") == 1
    return text


def write_entry(text):
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(text)


if __name__ == "__main__":
    write_entry(validate(ENTRY))
