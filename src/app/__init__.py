"""Application package and public entry points."""

from .paths import CONFIG_DIR, PROJ_DIR, ROOT_PKG_DIR, SRC_DIR
from .settings import Megabytes, settings
from .setup_logging import setup_logging

__all__ = [
    "CONFIG_DIR",
    "PROJ_DIR",
    "ROOT_PKG_DIR",
    "SRC_DIR",
    "Megabytes",
    "settings",
    "setup_logging",
]
