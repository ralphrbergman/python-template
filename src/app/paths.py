"""Filesystem path constants for the project layout."""

from os import getenv
from pathlib import Path

_MODULE_PATH = Path(__file__).resolve()


def _resolve_proj_root() -> Path:
    """Resolve and return project root directory `Path` object.

    Checks `APP_PROJ_DIR` first (supporting relative, user-expanded, or
    absolute paths), then falls back to inferring the root relative to
    `paths.py`.

    Raises:
      FileNotFoundError: If the inferred project root directory
        does not exist.

    Returns:
      Resolved project root `Path` object.
    """
    override = getenv("APP_PROJ_DIR")

    if override:
        return Path(override).expanduser().resolve()

    candidate = _MODULE_PATH.parents[2]

    if not candidate.is_dir():
        raise FileNotFoundError(
            f"Could not resolve project root directory from {_MODULE_PATH}."
        )

    return candidate


# Root directory of the project.
PROJ_DIR = _resolve_proj_root()

# Source root when using an src-layout; falls back to
# PROJ_DIR in flattened layout.
SRC_DIR = PROJ_DIR / "src" if (PROJ_DIR / "src").is_dir() else PROJ_DIR

# Primary Python package directory containing this module.
ROOT_PKG_DIR = _MODULE_PATH.parent

# Project configuration file directory.
CONFIG_DIR = PROJ_DIR / "config"
