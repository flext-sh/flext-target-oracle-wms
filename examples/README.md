# Oracle WMS Target - Examples

Each file runs by itself and prints what it did. The test suite runs all of them.

| File                                   | Shows                                              |
| -------------------------------------- | -------------------------------------------------- |
| `example_01_basic_usage.py`            | stream registration and the files of a Singer run  |
| `example_02_batch_processing.py`       | record batches built for a stream                  |
| `example_03_error_handling.py`         | failures returned as results                       |
| `example_04_factory_usage.py`          | the target built from a validated configuration    |
| `example_05_advanced_configuration.py` | configuration with every load option               |

```bash
python -m examples.example_01_basic_usage
```

The command is `target-oracle-wms --config FILE < messages`. This target has no store
yet: it accepts schemas and refuses every record with exit 1, so no position moves past a
record that exists nowhere.
