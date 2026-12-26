# Copyright (c) 2026 Ralph Rainer Bergman
# SPDX-License-Identifier: MIT

"""Source of project settings class powered by pydantic-settings."""

import platform
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, BeforeValidator, EmailStr, Field
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    PyprojectTomlConfigSettingsSource,
    SettingsConfigDict,
    TomlConfigSettingsSource,
)

from app.paths import CONFIG_DIR


def _megabytes_to_bytes(value: int) -> int:
    """Convert and return bytes sum of megabytes sum int.

    Args:
      value: Megabytes sum int.

    Returns:
      Bytes sum equivalent of megabytes sum.
    """
    return value * 1024 * 1024


Megabytes = Annotated[int, BeforeValidator(_megabytes_to_bytes)]


class AuthorModel(BaseModel):
    """Single project author / maintainer settings entry model.

    Attributes:
      name: Preferred author name.
      email: Publicly available email address of author.
    """

    name: str = Field(description="Preferred author name.")
    email: EmailStr = Field(
        description="Publicly available email address of author."
    )


class ApplicationLoggingModel(BaseModel):
    """Application logging settings model.

    Attributes:
      directory: Log file residing directory.
      disk_logging_enabled: Whether logging to disk is enabled.
      level: Root logger's log level int.
      max_file_count: Maximum amount of log files to preserve.
      max_file_size: Maximum amount of megabytes a single log file can
        accumulate over time.
    """

    directory: Path = Field(description="Log file residing directory.")
    disk_logging_enabled: bool = Field(
        description="Whether logging to disk is enabled."
    )
    level: Literal[10, 20, 30, 40, 50] = Field(
        description="Root logger's log level int."
    )
    max_file_count: int = Field(
        description="Maximum amount of log files to preserve.",
        ge=1,
    )
    max_file_size: Megabytes = Field(
        description="Maximum amount of megabytes a single log file "
        "can accumulate over time.",
        ge=1,
    )


class ApplicationModel(BaseModel):
    """Root application-related settings model.

    Attributes:
      logging: Application logging settings model.
      python_version: Used Python version.
        This is retrieved from platform.python_version method.
    """

    logging: ApplicationLoggingModel = Field(
        description="Application logging settings model."
    )
    python_version: str = Field(
        description="Used Python version.",
        default_factory=platform.python_version,
    )


class PyprojectProjectModel(BaseModel):
    """pyproject.toml [project] settings model.

    Attributes:
      name: Technical project name.
      version: Codebase version number str.
      authors: List of project authors.
      description: Technical project description.
    """

    name: str = Field(description="Technical project name.")
    version: str = Field(description="Codebase version number str.")
    authors: list[AuthorModel] = Field(description="List of project authors.")
    description: str = Field(description="Technical project description.")


class Settings(BaseSettings):
    """Centralized settings class.

    Attributes:
      application: Root application-related settings model.
      project: pyproject.toml [project] settings model.
    """

    model_config = SettingsConfigDict(
        extra="ignore",
        env_prefix="APP_",
        env_nested_delimiter="__",
        env_file=CONFIG_DIR / ".env",
        env_file_encoding="utf-8",
        pyproject_toml_table_header=(),
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        """Return a tuple of prioritized setting sources.

        The order of priority is as follows:
        Settings() values > Docker variables > Environment variables >
        .env variables > app.toml values > app.example.toml values >
        pyproject.toml values.
        """
        return (
            init_settings,
            file_secret_settings,
            env_settings,
            dotenv_settings,
            TomlConfigSettingsSource(
                settings_cls, toml_file=CONFIG_DIR / "app.toml"
            ),
            TomlConfigSettingsSource(
                settings_cls, toml_file=CONFIG_DIR / "app.example.toml"
            ),
            PyprojectTomlConfigSettingsSource(settings_cls),
        )

    # Environment configuration #

    # TOML configuration #
    application: ApplicationModel = Field(
        description="Root application-related settings model."
    )
    project: PyprojectProjectModel = Field(
        description="pyproject.toml [project] settings model."
    )


settings = Settings()
