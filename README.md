# Calculator

A simple arithmetic calculator using AST-based safe evaluation.

## Architecture

- **CLI Client**: Command-line interface for user input.
- **Calculator Service**: Core engine that parses and evaluates expressions using Python's `ast` module.

## Usage

### Interactive mode

```bash
python -m calculator
```

### Single expression

```bash
python -m calculator "2 + 3 * 4"
```

### Installed as a script

```bash
pip install .
calculator "(10 + 5) / 3"
```

## Running tests

```bash
pytest
```
