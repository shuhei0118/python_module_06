"""Validate light-spell ingredients while avoiding a circular import."""


def validate_ingredients(ingredients: str) -> str:
    """Return the ingredients followed by VALID or INVALID."""
    from .light_spellbook import light_spell_allowed_ingredients

    lowered_ingredients = ingredients.lower()
    allowed = light_spell_allowed_ingredients()
    status = (
        "VALID"
        if any(item in lowered_ingredients for item in allowed)
        else "INVALID"
    )
    return f"{ingredients} - {status}"
