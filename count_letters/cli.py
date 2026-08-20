"""Command-line interface for the count-letters package."""

import argparse

from count_letters.collection import count_unique_letters, open_and_read_file


def cli_function() -> None:
    """Parse CLI arguments and print the count of unique characters."""
    parser = argparse.ArgumentParser(description="Count letters that occur only once")

    parser.add_argument(
        "-s",
        "--string",
        type=str,
        help="your_string",
    )
    parser.add_argument(
        "-f",
        "--file",
        type=str,
        help="path_to_text_file",
    )

    args = parser.parse_args()
    if args.file:
        try:
            text = open_and_read_file(args.file)
        except FileNotFoundError:
            parser.error("Файл не знайдено")
    elif args.string:
        text = args.string
    else:
        parser.error("Обовʼязково потрібно передати --string або --file")

    result = count_unique_letters(text)
    print(result)


if __name__ == "__main__":
    cli_function()
