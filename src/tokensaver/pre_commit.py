"""The `tokensaver-scan` pre-commit hook: scan the files pre-commit passes in.

pre-commit appends the changed file paths to the hook entry, and
`tokensaver scan` takes folders, so this wrapper measures exactly those files
and prints the same table. It only reads files, so it can never change a commit.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from rich.console import Console

from tokensaver.output import render_scan
from tokensaver.pricing import PriceDataError, UnknownModelError, load_prices
from tokensaver.scan import DEFAULT_PATTERNS, scan_files

DEFAULT_MODEL = "gpt-4o"


def _fail(message: str) -> int:
    Console(stderr=True, highlight=False).print(f"[red]Error:[/red] {message}", markup=True)
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="tokensaver-scan",
        description="Show the token count, cost and possible savings of prompt files. "
        "Reads files only; never edits them.",
    )
    parser.add_argument(
        "files", nargs="*", metavar="FILE", help="Files to scan (pre-commit passes them)."
    )
    parser.add_argument(
        "-m",
        "--model",
        default=DEFAULT_MODEL,
        help=f"Model to measure on (default: {DEFAULT_MODEL}).",
    )
    parser.add_argument(
        "--prices", type=Path, help="Your own prices.json instead of the bundled one."
    )
    args = parser.parse_args(argv)
    if not args.files:
        return 0  # pre-commit runs the hook only when matching files changed
    try:
        table = load_prices(args.prices)
        info = table.get(args.model)
    except FileNotFoundError:
        return _fail(f"Prices file not found: {args.prices}")
    except (PriceDataError, ValueError) as error:
        return _fail(f"Invalid prices file: {error}")
    except UnknownModelError as error:
        return _fail(f"{error} Run 'tokensaver models' to list them.")
    try:
        result = scan_files([Path(name) for name in args.files], info)
    except FileNotFoundError as error:
        return _fail(f"File not found: {error.filename}")
    render_scan(Console(highlight=False), result, table, "staged files", " ".join(DEFAULT_PATTERNS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
