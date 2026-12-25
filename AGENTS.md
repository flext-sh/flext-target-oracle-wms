# AGENTS.md — flext-target-oracle-wms

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_target_oracle_wms` · deps: `flext-cli`, `flext-core`,
`flext-db-oracle`, `flext-meltano`, `flext-observability`, `flext-oracle-wms`

## Overview

Singer **target** (loader) for Oracle WMS. Thin driver over `flext-meltano` (ADR-006),
delegating WMS logic to `flext-oracle-wms`.

## Structure

```text
src/flext_target_oracle_wms/
├── api.py            # FlextTargetOracleWmsService(FlextMeltanoTargetServiceBase)
├── cli.py            # main() -> FlextTargetOracleWmsService().cli_main()
├── _utilities/
│   ├── client.py     # FlextTargetOracleWmsUtilitiesClient
│   │                 # (CatalogManager, StreamProcessor, Target)
│   ├── helpers.py    # FlextTargetOracleWmsUtilitiesHelpers
│   │                 # (WMSTableManager, WMSDataTransformer, etc.)
│   └── service_runtime.py   # FlextTargetOracleWmsServiceRuntime — WMS target + sink creation
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
├── _config.py _settings.py   # private config/settings
└── config/           # execution parametrization (YAML)
```

## Code Map

| Symbol                               | Kind  | Location                        | Role                                     |
| ------------------------------------ | ----- | ------------------------------- | ---------------------------------------- |
| `FlextTargetOracleWmsService`        | class | `api.py`                        | target service; delegates to the runtime |
| `FlextTargetOracleWmsServiceRuntime` | class | `_utilities/service_runtime.py` | WMS sink creation + transform            |

## Conventions (specific to this package)

- **This target has no store yet.** It transforms each record and then refuses it, so the
  command exits 1 and returns no position (ADR-006). It succeeds only on a stream
  without records. Add the store in `_utilities/client.py` when a consumer exists.
- **One canonical service path** through `api.py` + `service_runtime.py` — no parallel
  `simple_api` branch. WMS config uses namespaced settings.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

```bash
make setup
make check
make tests
```
