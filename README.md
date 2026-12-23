# GenXora Open Tools

Early-stage open-source utilities for small retailers.

## Catalog Validator

A dependency-free Python 3 CLI for checking missing product names and SKUs, duplicate SKUs, invalid prices and stock counts. Runs locally without transmitting data.

```sh
python catalog_validator.py examples/catalog.csv
python -m unittest discover -s tests
```

Required CSV columns: `sku,name,price,stock`. Prices must be finite nonnegative numbers; stock must be a nonnegative integer. Output is JSON. Exit codes: 0 valid, 1 validation issues, 2 input or usage error.

Contributions and bug reports are welcome. Do not post private customer data. This is an initial implementation, not production-certified.

See LICENSE for licensing terms.
