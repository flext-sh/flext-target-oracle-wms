"""Internal runtime adapters for the target-oracle-wms service facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from pathlib import Path

from flext_meltano import u

from flext_target_oracle_wms import FlextTargetOracleWmsSinger, c, m, p, t
from flext_target_oracle_wms._utilities import FlextTargetOracleWmsUtilitiesClient


class FlextTargetOracleWmsServiceRuntime:
    """Service-runtime adapters used by the target-oracle-wms facade."""

    @classmethod
    def create_sink(
        cls,
        *,
        stream_name: str,
        schema: t.JsonMapping,
        key_properties: t.StrSequence,
        target_config: t.JsonMapping,
    ) -> p.Meltano.SingerDrainSink:
        """Create the service-level Singer sink adapter.

        Args:
            stream_name: Name of the Singer stream the sink receives.
            schema: Singer schema describing the stream's record structure.
            key_properties: Singer key properties of the stream.
            target_config: Scalar target configuration applied to the runtime.

        Returns:
            The resulting ``p.Meltano.SingerDrainSink``.

        Raises:
            RuntimeError: If the Oracle WMS runtime rejects the stream schema.

        """
        normalized_target_config = u.normalize_to_json_mapping(target_config)
        runtime_target = FlextTargetOracleWmsUtilitiesClient.Target(
            normalized_target_config
        )
        normalized_schema = cls.normalize_flat_schema(schema)
        schema_message = m.Meltano.SingerSchemaMessage.model_validate({
            "type": "SCHEMA",
            c.ProcessingMode.STREAM: stream_name,
            "schema": normalized_schema,
            "key_properties": key_properties,
        })
        schema_result = runtime_target.handle_schema_message(schema_message)
        if schema_result.failure:
            msg = schema_result.error or "Oracle WMS runtime rejected the schema"
            raise RuntimeError(msg)
        return FlextTargetOracleWmsSinger.Sink.create(
            runtime_target=runtime_target,
            target=FlextTargetOracleWmsSinger.SingerTarget(
                config=u.json_dict_adapter().validate_python(normalized_target_config),
                validate_config=False,
            ),
            stream_name=stream_name,
            schema=normalized_schema,
            key_properties=key_properties,
        )

    @staticmethod
    def normalize_flat_schema(schema: t.JsonMapping) -> t.JsonDict:
        """Normalize a flat Singer schema to the WMS runtime contract.

        Args:
            schema: Flat Singer schema mapping to normalize.

        Returns:
            The resulting ``t.JsonDict``.

        """
        return {
            key: (str(value) if isinstance(value, Path) else value)
            for key, value in schema.items()
        }


__all__: list[str] = ["FlextTargetOracleWmsServiceRuntime"]
