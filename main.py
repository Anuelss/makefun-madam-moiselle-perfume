#!/usr/bin/env python3
"""Write a compact DIY perfume recipe to the entry output file."""

from pathlib import Path


RECIPE = (
    "Madam Moiselle-inspired DIY 10ml perfumer alcohol+drops: "
    "top orange6 mandarin4 bergamot4 orange-blossom3; "
    "heart Turkish-rose5 jasmine4 ylang-ylang2 mimosa2; "
    "base patchouli4 white-musk3 vanilla3 vetiver2 tonka2 opoponax1. "
    "Macerate 3wk dark, shake daily. Patch-test; ext. only."
)


def choose_destination() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-check"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert 1 <= len(RECIPE) <= 280, "entry must fit the 1-280 character gate"
    assert RECIPE.strip(), "entry must not be only whitespace"
    destination = choose_destination()
    destination.write_text(RECIPE, encoding="utf-8")
    written_back = destination.read_text(encoding="utf-8")
    assert written_back == RECIPE, "read-back differs from the recipe text"
    print(f"wrote {len(RECIPE)} characters to {destination}")


if __name__ == "__main__":
    main()
