"""Simple greeting CLI."""

import argparse


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Greet a user by name.")
    parser.add_argument("--name", help="Name of the user to greet.")
    parser.add_argument(
        "--greeting",
        default="안녕하세요",
        help="Greeting message to use. Defaults to 안녕하세요.",
    )
    return parser.parse_args()


def main() -> None:
    """Run the greeting CLI."""
    args = parse_args()
    name = args.name or input("Enter your name: ").strip()

    print(f"{args.greeting}, {name}!")


if __name__ == "__main__":
    main()
