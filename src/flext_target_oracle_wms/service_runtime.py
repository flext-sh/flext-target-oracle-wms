"""Internal runtime adapters for the target-oracle-wms service facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import override

from flext_meltano import FlextMeltanoSingerSdk, u

from flext_target_oracle_wms import c, m, t
from flext_target_oracle_wms._utilities import FlextTargetOracleWmsUtilitiesClient


class FlextTargetOracleWmsSinger:
    """Native target classes loaded by the sink factory."""

    class SingerTarget(FlextMeltanoSingerSdk.SingerTargetBase):
        """Minimal Singer target used by the service facade."""

        name = c.TargetOracleWms.TARGET_NAME

    class Sink(FlextMeltanoSingerSdk.SingerSinkBase):
        """Singer sink adapter delegating records to the Oracle WMS runtime."""

        name = "target-oracle-wms-sink"
        _runtime_target: FlextTargetOracleWmsUtilitiesClient.Target

        @classmethod
        def create(
            cls,
            runtime_target: FlextTargetOracleWmsUtilitiesClient.Target,
            target: FlextMeltanoSingerSdk.SingerTargetBase,
            stream_name: str,
            schema: t.JsonDict,
            key_properties: t.StrSequence,
        ) -> FlextTargetOracleWmsSinger.Sink:
            """Create an adapter sink and attach the Oracle WMS runtime target.

            Args:
                runtime_target: Oracle WMS runtime target receiving records.
                target: Singer target base instance owning the sink.
                stream_name: Name of the Singer stream the sink receives.
                schema: Normalized Singer schema for the stream.
                key_properties: Singer key properties of the stream.

            Returns:
                The resulting ``FlextTargetOracleWmsSinger.Sink``.

            """
            service_sink = cls(
                target=target,
                stream_name=stream_name,
                schema=schema,
                key_properties=key_properties,
            )
            service_sink._runtime_target = runtime_target
            return service_sink

        @override
        def process_record(self, record: t.JsonMapping, context: t.JsonMapping) -> None:
            """Process a single record through the Oracle WMS runtime.

            Args:
                record: Raw record mapping received for the stream.
                context: Singer record context supplied by the target pipeline.

            Raises:
                RuntimeError: If ``result.failure``.

            """
            _ = context
            result = self._runtime_target.handle_record_message(
                m.Meltano.SingerRecordMessage.model_validate({
                    "type": "RECORD",
                    c.ProcessingMode.STREAM: self.stream_name,
                    "record": u.normalize_to_json_mapping(record),
                }),
            )
            if result.failure:
                msg = result.error or "Oracle WMS runtime rejected the record"
                raise RuntimeError(msg)

        @override
        def process_batch(self, context: t.JsonMapping) -> None:
            """Accept a Singer batch without additional processing.

            Args:
                context: Singer batch context supplied by the target pipeline.

            """
            _ = context


__all__: list[str] = ["FlextTargetOracleWmsSinger"]
