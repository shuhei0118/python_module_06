"""Intentionally complete the circular dependency of the dark grimoire."""

from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    """Return the ingredients followed by VALID or INVALID."""
    lowered_ingredients = ingredients.lower()
    allowed = dark_spell_allowed_ingredients()
    status = (
        "VALID"
        if any(item in lowered_ingredients for item in allowed)
        else "INVALID"
    )
    return f"{ingredients} - {status}"
