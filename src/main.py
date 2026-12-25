# Copyright (c) 2026 Ralph Rainer Bergman
# SPDX-License-Identifier: MIT

"""Project entry point module."""

import sys

from app.settings import settings


def main() -> None:
    """Entry point method."""
    print(
        f"Hello, World! I am {settings.project.name} | "
        f"Version {settings.project.version} | "
        f"Python {settings.application.python_version}"
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
