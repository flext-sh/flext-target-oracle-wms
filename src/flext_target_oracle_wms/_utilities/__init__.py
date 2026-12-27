# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Oracle Wms. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_oracle_wms._utilities.client import (
        FlextTargetOracleWmsUtilitiesClient,
    )
    from flext_target_oracle_wms._utilities.helpers import (
        FlextTargetOracleWmsUtilitiesHelpers,
    )
    from flext_target_oracle_wms._utilities.service_runtime import (
        FlextTargetOracleWmsServiceRuntime,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetOracleWmsServiceRuntime": ".service_runtime",
    "FlextTargetOracleWmsUtilitiesClient": ".client",
    "FlextTargetOracleWmsUtilitiesHelpers": ".helpers",
}
__all__ = (
    "FlextTargetOracleWmsServiceRuntime",
    "FlextTargetOracleWmsUtilitiesClient",
    "FlextTargetOracleWmsUtilitiesHelpers",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
