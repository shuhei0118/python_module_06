"""Brew potions from elements."""

from .elements import create_fire, create_water


def brew_strength_potion() -> str:
    """Return a strength potion made from fire and water."""
    return (
        f"Strength potion brewed with '{create_fire()}' "
        f"and '{create_water()}'"
    )
