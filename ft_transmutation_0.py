"""Test direct access to the transmutation recipe file."""

import alchemy.transmutation.recipes


def main() -> None:
    """Display the direct-file transmutation test."""
    print("=== Transmutation 0 ===")
    print()
    print("Using file alchemy/transmutation/recipes.py directly")
    print()
    print("Testing lead to gold:")
    print(alchemy.transmutation.recipes.lead_to_gold())


if __name__ == "__main__":
    main()
