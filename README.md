# Count Letters

`count-letters` is a simple Python package that counts characters that appear only once in a text.

You can pass text directly or read text from a file.

## Requirements

- Python 3.10 or newer

## Installation

Install the package with pip:

```bash
pip install count-letters
```

## Usage

After installation, use the `count-letters` command.

### Count characters in a string

```bash
count-letters --string "hello"
```

Short version:

```bash
count-letters -s "hello"
```

Output:

```text
3
```

### Count characters from a file

```bash
count-letters --file text.txt
```

Short version:

```bash
count-letters -f text.txt
```

The file must contain UTF-8 text.

### Using both arguments

If `--file` and `--string` are used together, the file has priority.

```bash
count-letters --string "hello" --file text.txt
```

In this case, the program reads and processes `text.txt`.

## Help

To see all available options:

```bash
count-letters --help
```

## Development

Install the project and development dependencies:

```bash
uv sync
```

Run tests:

```bash
uv run pytest
```

Run code checks:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy count_letters tests
```

## Build

Build the package with:

```bash
uv build
```

The built package files will be created in the `dist` directory.