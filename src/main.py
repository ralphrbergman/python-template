# Copyright (c) 2026 Ralph Rainer Bergman
# SPDX-License-Identifier: MIT

"""Project entry point module."""

import sys
from logging import getLogger

from app.settings import settings
from app.setup_logging import setup_logging


def main() -> None:
    """Entry point method."""
    setup_logging()
    logger = getLogger("app.main")

    logger.info(
        "Hello, World! I am %s | Version %s | Python %s",
        settings.project.name,
        settings.project.version,
        settings.application.python_version,
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
