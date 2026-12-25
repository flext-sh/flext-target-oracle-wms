"""target-oracle-wms through its console entry point.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from flext_infra import FlextInfraTestRunner
from flext_tests import FlextTestsSingerTargetContract

from tests import main, tm, u

if TYPE_CHECKING:
    from pathlib import Path

    from tests import t


class TestsFlextTargetOracleWmsOracleWmsCli(FlextTestsSingerTargetContract):
    """This target has no store, so a record fails its command with no position."""

    @staticmethod
    @override
    def main(args: t.StrSequence) -> int:
        return main(args)

    @staticmethod
    @override
    def arguments(directory: Path) -> t.StrSequence:
        return [
            "--config",
            u.Tests.write_config_file(u.Tests.valid_config_json(), directory),
        ]

    @staticmethod
    @override
    def stored(directory: Path) -> int:
        _ = directory
        return 0

    @staticmethod
    def test_a_stream_without_records_succeeds(tmp_path: Path) -> None:
        """The schema is accepted and the position returned; nothing was lost."""
        output = u.Tests.cli_in_process(
            main,
            TestsFlextTargetOracleWmsOracleWmsCli.arguments(tmp_path),
            stdin="\n".join((
                u.Tests.schema_msg("orders").model_dump_json(by_alias=True),
                '{"type":"STATE","value":{"n":1}}',
            )),
        )
        tm.that(output.exit_code, eq=0)
        tm.that(output.stdout, eq='{"n":1}\n')

    @staticmethod
    @FlextInfraTestRunner.nodes.mark.parametrize("content", [None, "[1, 2, 3]"])
    def test_an_unusable_configuration_fails(
        tmp_path: Path, content: str | None
    ) -> None:
        """A missing file and a file that is not an object fail the command."""
        path = (
            str(tmp_path / "missing.json")
            if content is None
            else u.Tests.write_config_file(content, tmp_path)
        )
        output = u.Tests.cli_in_process(main, ["--config", path], stdin="")
        tm.that(output.exit_code, eq=1)
