# Ecommerce Feed Toolkit

Initial Python 3.10+ command-line prototype. No external dependencies.

Run from the repository root:

```sh
python feed_toolkit.py examples/catalog.csv output.csv --markup 35
python -m unittest -v
```

Input columns: sku, title, cost, stock. Costs must be nonnegative decimal numbers and stock nonnegative integers. Duplicate SKUs are rejected. Price is cost plus percentage markup, not gross margin; tax is not calculated. Output uses the same currency as input.

Roadmap (not implemented): XLSX/XML/JSON, configurable column mapping, Google Merchant Center export, MerchantPro and WooCommerce adapters, web UI and Docker packaging.

Only synthetic examples are included. Do not commit credentials or real customer data.
