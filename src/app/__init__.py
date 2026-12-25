"""Application package and public entry points."""

from .paths import CONFIG_DIR, PROJ_DIR, ROOT_PKG_DIR, SRC_DIR
from .settings import settings

__all__ = ["CONFIG_DIR", "PROJ_DIR", "ROOT_PKG_DIR", "SRC_DIR", "settings"]
