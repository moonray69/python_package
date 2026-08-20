from unittest.mock import Mock, patch

import pytest

from count_letters.cli import cli_function
from count_letters.collection import count_unique_letters


@pytest.mark.parametrize(
    "expected, arg",
    [
        (6, "Привіт"),
        (6, "Залишилося"),
        (3, "123"),
        (1, "11334"),
        (1, "а"),
        (0, ""),
        (1, " "),
        (2, "error"),
    ],
)
def test_count_unique_letters(expected: int, arg: str) -> None:
    assert count_unique_letters(arg) == expected


def test_cache() -> None:
    count_unique_letters.cache_clear()
    count_unique_letters("hello")
    count_unique_letters("hello")

    cache_info = count_unique_letters.cache_info()
    assert cache_info.misses == 1
    assert cache_info.hits == 1


def test_not_use_cache() -> None:
    count_unique_letters.cache_clear()
    count_unique_letters("hello")
    count_unique_letters("error")

    cache_info = count_unique_letters.cache_info()
    assert cache_info.misses == 2
    assert cache_info.hits == 0


@patch("count_letters.cli.argparse.ArgumentParser.parse_args")
@patch("count_letters.cli.count_unique_letters")
def test_cli(mock_count: Mock, mock_args: Mock) -> None:
    args = Mock()
    args.string = "hello"
    args.file = None
    mock_args.return_value = args

    cli_function()
    mock_count.assert_called_once_with("hello")


@patch("count_letters.cli.argparse.ArgumentParser.parse_args")
@patch("count_letters.cli.open_and_read_file")
@patch("count_letters.cli.count_unique_letters")
def test_cli_file(
    mock_count: Mock,
    mock_read_file: Mock,
    mock_args: Mock,
) -> None:

    args = Mock()
    args.string = None
    args.file = "test.txt"
    mock_args.return_value = args

    mock_read_file.return_value = "hello"
    cli_function()

    mock_read_file.assert_called_once_with("test.txt")
    mock_count.assert_called_once_with("hello")


@patch("count_letters.cli.argparse.ArgumentParser.parse_args")
@patch("count_letters.cli.open_and_read_file")
@patch("count_letters.cli.count_unique_letters")
def test_cli_file_has_priority(
    mock_count: Mock,
    mock_read_file: Mock,
    mock_args: Mock,
) -> None:

    args = Mock()
    args.string = "ignored string"
    args.file = "test.txt"
    mock_args.return_value = args

    mock_read_file.return_value = "file text"
    cli_function()

    mock_read_file.assert_called_once_with("test.txt")
    mock_count.assert_called_once_with("file text")
