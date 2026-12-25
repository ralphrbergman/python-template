# Copyright (c) 2026 Ralph Rainer Bergman
# SPDX-License-Identifier: MIT

"""Project entry point module."""

import sys


def main() -> None:
    """Entry point method."""
    print("Hello, World!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
