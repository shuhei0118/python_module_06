"""Recipes for changing one substance into another."""

from alchemy.elements import create_air, create_fire

from ..potions import brew_strength_potion


def lead_to_gold() -> str:
    """Return the recipe for transmuting lead into gold."""
    return (
        f"Recipe transmuting Lead to Gold: brew '{create_air()}' "
        f"and '{brew_strength_potion()}' mixed with '{create_fire()}'"
    )
