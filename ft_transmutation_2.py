"""Test access to transmutation through alchemy alone."""

import alchemy


def main() -> None:
    """Display the alchemy-package transmutation test."""
    print("=== Transmutation 2 ===")
    print()
    print("Import alchemy module only")
    print()
    print("Testing lead to gold:")
    print(alchemy.transmutation.lead_to_gold())


if __name__ == "__main__":
    main()
