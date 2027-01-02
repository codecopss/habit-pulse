"""Command-line entry point for HabitPulse CLI."""

import argparse
import sys


def build_parser() -> argparse.ArgumentParser:
    """Create the top-level CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="habit-pulse",
        description="Lightweight CLI habit and daily streak tracker.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )
    subparsers = parser.add_subparsers(dest="command")
    subparsers.add_parser("health", help="Verify that the CLI runs cleanly.")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the HabitPulse CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
