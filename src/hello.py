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


def prompt_for_name() -> str:
    """Prompt until the user enters a non-empty name."""
    while True:
        name = input("상대방의 이름을 입력하세요: ").strip()
        if name:
            return name

        print("이름은 비워둘 수 없습니다.")


def main() -> None:
    """Run the greeting CLI."""
    args = parse_args()
    name = args.name or prompt_for_name()

    print(f"{args.greeting}, {name}!")


if __name__ == "__main__":
    main()
