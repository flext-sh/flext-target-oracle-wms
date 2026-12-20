"""Settings for flext-target-oracle-wms — layer-0 strict.

Imports only stdlib + the tier base facade (``FlextMeltanoSettings``/``m``).
All runtime fields are inherited from the base by MRO; this class only scopes the
env prefix. No ``c/t/p/m/u/r`` imports, no project imports, no accessor/factory
methods — construction goes through ``fetch_global`` / ``model_validate``.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Annotated

from flext_meltano import FlextMeltanoSettings, m
from pydantic_settings import SettingsConfigDict


class FlextTargetOracleWmsSettings(FlextMeltanoSettings):
    """Runtime configuration for target Oracle WMS (fields inherited from base)."""

    model_config = SettingsConfigDict(
        env_prefix="FLEXT_TARGET_ORACLE_WMS_",
        extra="ignore",
    )

    class _TargetOracleWms(m.StrictModel):
        """Namespaced Oracle WMS connection defaults."""

        username: Annotated[str, m.Field(description="Oracle WMS username")] = "oracle"
        password: Annotated[str, m.Field(description="Oracle WMS password")] = ""

    TargetOracleWms: Annotated[
        _TargetOracleWms,
        m.Field(description="Oracle WMS connection defaults."),
    ] = _TargetOracleWms()


settings: FlextTargetOracleWmsSettings
"""The process-wide validated settings singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTargetOracleWmsSettings:
    """Resolve the settings singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "settings":
        return FlextTargetOracleWmsSettings.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTargetOracleWmsSettings", "settings"]
