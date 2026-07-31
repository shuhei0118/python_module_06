"""Demonstrate a safely resolved circular dependency."""

import alchemy.grimoire


def main() -> None:
    """Display the successful light-spell test."""
    print("=== Kaboom 0 ===")
    print()
    print("Using grimoire module directly")
    print()
    print("Testing record light spell:")
    result = alchemy.grimoire.light_spell_record(
        "Fantasy", "Earth, wind and fire"
    )
    print(result)


if __name__ == "__main__":
    main()
