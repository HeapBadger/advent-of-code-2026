#!/usr/bin/env python3

from pathlib import Path


def read_input(filename: str) -> list[str]:
    """Read file and return a list of non-empty file lines."""

    file_path = Path(filename).resolve()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]

    except FileNotFoundError:
        raise FileNotFoundError(f"Input file not found: {file_path}") from None

    except PermissionError:
        raise PermissionError(
            f"Permission denied when accessing \
                        : {file_path}"
        ) from None

    except OSError as err:
        raise OSError(f"File error occured: {err}") from err
