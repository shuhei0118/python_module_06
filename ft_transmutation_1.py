"""Test direct access to the transmutation module."""

import alchemy.transmutation


def main() -> None:
    """Display the transmutation-module test."""
    print("=== Transmutation 1 ===")
    print()
    print("Import transmutation module directly")
    print()
    print("Testing lead to gold:")
    print(alchemy.transmutation.lead_to_gold())


if __name__ == "__main__":
    main()
