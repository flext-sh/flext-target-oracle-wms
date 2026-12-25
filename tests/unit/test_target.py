"""Tests for FlextTargetOracleWms runtime.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_infra import FlextInfraTestRunner

from tests import c, m, tm, u


class TestsFlextTargetOracleWmsTarget:
    """Tests for FlextTargetOracleWms initialization.

    WMS-specific: targets Oracle WMS singer protocol directly.
    """

    @staticmethod
    def test_init_with_valid_config() -> None:
        """Test init with valid config."""
        target = u.TargetOracleWms.Target(u.Tests.valid_config())
        tm.that(target.name, eq=c.TargetOracleWms.TARGET_NAME)
        tm.that(target.settings, none=False)

    @staticmethod
    def test_init_with_invalid_config_raises() -> None:
        """Test init with invalid config raises."""
        with FlextInfraTestRunner.nodes.raises(c.ValidationError):
            u.TargetOracleWms.Target({"bad": "settings"})

    @staticmethod
    def test_invalid_load_method_rejected() -> None:
        # load_method is typed as the LoadMethods.Method enum, so an unknown value
        # is rejected at construction (data-shape validation lives in the model).
        """Test invalid load method rejected."""
        with FlextInfraTestRunner.nodes.raises(c.ValidationError):
            m.TargetOracleWms.WmsTargetConfig.model_validate({
                **u.Tests.valid_config(),
                "load_method": "BOGUS",
            })

    @staticmethod
    def test_valid_load_method_accepted() -> None:
        """Test valid load method accepted."""
        config = m.TargetOracleWms.WmsTargetConfig.model_validate({
            **u.Tests.valid_config(),
            "load_method": c.TargetOracleWms.LoadMethods.Method.UPSERT,
        })
        tm.that(config.load_method, eq=c.TargetOracleWms.LoadMethods.Method.UPSERT)

    @staticmethod
    def test_handle_schema_success() -> None:
        """Test handle schema success."""
        target = u.TargetOracleWms.Target(u.Tests.valid_config())
        msg = u.Tests.schema_msg("orders")
        result = target.handle_schema_message(msg)
        tm.ok(result)

    @staticmethod
    def test_schema_registered_in_catalog() -> None:
        """Test schema registered in catalog."""
        target = u.TargetOracleWms.Target(u.Tests.valid_config())
        msg = u.Tests.schema_msg("items")
        target.handle_schema_message(msg)
        tm.ok(target.catalog_manager.get_stream("items"))

    @staticmethod
    def test_record_without_schema_fails() -> None:
        """Test record without schema fails."""
        target = u.TargetOracleWms.Target(u.Tests.valid_config())
        msg = u.Tests.record_msg("orphan", {"id": c.ParserBooleanToken.ONE})
        result = target.handle_record_message(msg)
        tm.fail(result)
        tm.that((result.error or "").lower(), has="schema not registered")

    @staticmethod
    def test_record_after_schema_is_refused() -> None:
        """A valid record fails, because this target stores nothing yet."""
        target = u.TargetOracleWms.Target(u.Tests.valid_config())
        schema = u.Tests.schema_msg("s")
        target.handle_schema_message(schema)
        record = u.Tests.record_msg("s", {"id": c.ParserBooleanToken.ONE})
        result = target.handle_record_message(record)
        tm.that(tm.fail(result), has="has no store")
