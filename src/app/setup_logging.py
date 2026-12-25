# Copyright (c) 2026 Ralph Rainer Bergman
# SPDX-License-Identifier: MIT

"""Module providing a root logger setup method."""

from logging import Formatter, Logger, StreamHandler, getLogger
from logging.handlers import RotatingFileHandler
from sys import stdout

from app.settings import settings

log_settings = settings.application.logging


def setup_logging(log_level: int = log_settings.level) -> Logger:
    """Setup root logger "app".

    Calling this method adds a stdout stream handler &
    optionally a rotating file handler.

    Args:
      log_level: Root logger log level int override.

    Note:
      Do not directly use the returned logger.
        Prefer calling getLogger(__name__) in a package module.

    Returns:
      Configured root logger object.
    """
    logger = getLogger("app")
    logger.setLevel(log_level)

    fmt = Formatter(
        fmt="%(asctime)s [%(levelname)s] "
        "[%(filename)s|%(lineno)d]: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    stream_hdlr = StreamHandler(stream=stdout)
    stream_hdlr.setFormatter(fmt)
    stream_hdlr.setLevel(log_level)

    logger.addHandler(stream_hdlr)

    if log_settings.disk_logging_enabled:
        try:
            file_hdlr = RotatingFileHandler(
                filename=log_settings.directory / "app.log",
                maxBytes=log_settings.max_file_size,
                backupCount=log_settings.max_file_count,
            )
            file_hdlr.setFormatter(fmt)
            file_hdlr.setLevel(log_level)

            logger.addHandler(file_hdlr)
        except OSError as e:
            logger.warning(
                "Failed to add disk log handler to application logger."
                "Error: %s",
                e,
            )

    return logger
