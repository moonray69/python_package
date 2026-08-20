"""Core functions for counting unique characters and reading text files."""

from collections import Counter
from functools import lru_cache


@lru_cache(maxsize=None)
def count_unique_letters(text: str) -> int:
    """Return the number of characters that occur exactly once in the text."""
    char_counts = Counter(text)
    unique_count = sum(count == 1 for count in char_counts.values())
    return unique_count


def open_and_read_file(filename: str) -> str:
    """Read and return UTF-8 text from the specified file."""
    with open(filename, encoding="utf-8") as f:
        text = f.read()
        return text
