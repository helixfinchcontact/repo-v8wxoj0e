# repo-v8wxoj0e

A Python utility library with comprehensive test coverage.

## Modules

- **Calculator** (`src/utils/calculator.py`) - Math operations: arithmetic, statistics, primes, fibonacci, etc.
- **StringUtils** (`src/utils/string_utils.py`) - String manipulation: slugify, Caesar cipher, case conversion, text wrapping, etc.
- **DataProcessor** (`src/utils/data_processor.py`) - Data transformations: flatten, chunk, group_by, pivot, CSV/JSON conversion, etc.
- **Validators** (`src/utils/validators.py`) - Input validation: email, URL, IP, phone, credit card (Luhn), password strength, UUID, etc.
- **FileHandler** (`src/utils/file_handler.py`) - File operations: read/write text/JSON, list files, copy, delete, etc.

## Setup

```bash
pip install -e ".[dev]"
```

## Running Tests

```bash
# Run tests with coverage report
pytest

# Run tests for a specific module
pytest tests/test_calculator.py
```

## Coverage

All modules have 100% test coverage (312 tests total).
