---
license: cc-by-4.0
pretty_name: Apidly GPU price history
language: [en]
tags: [gpu, cloud-gpu, pricing, price-history, open-data]
size_categories: [1K<n<10K]
task_categories: [other]
configs:
  - config_name: default
    data_files: data/price-history.csv
---

# Apidly GPU price history

[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](./LICENSE)
[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](./LICENSE-CODE)
[![Live page](https://img.shields.io/badge/live-apidly.com%2Fpricing%2Fhistory-informational)](https://apidly.com/pricing/history)

The daily lowest hourly price of each GPU on [Apidly](https://apidly.com), for single-GPU servers, from 2026-11-21 onwards. These are Apidly's own list prices, billed per second; the same numbers are drawn on [apidly.com/pricing/history](https://apidly.com/pricing/history). The file is refreshed every day from the public CSV at `https://apidly.com/api/public/price-history.csv`.

```bash
git clone https://github.com/apidly-ltd/apidly-gpu-price-history && cd apidly-gpu-price-history
python3 scripts/validate.py   # prints: OK: <n> rows
```

## Columns

| Column | Meaning |
|---|---|
| `day` | UTC date (YYYY-MM-DD) |
| `gpu_family` | GPU family slug, as in `https://apidly.com/gpu/<gpu_family>` |
| `gpu_model` | GPU name |
| `gpu_count` | GPUs per server (1 in this file) |
| `min_price_per_hour_usd` | Lowest hourly price that day, in US dollars |

## Latest complete day (2026-12-25), a selection

| GPU | From, per hour |
|---|---:|
| RTX 3090 | $0.40 |
| RTX 4090 | $0.77 |
| RTX A6000 | $1.05 |
| RTX 5090 | $1.17 |
| L40S | $1.47 |
| A100 SXM4 | $1.42 |
| H100 SXM | $3.46 |
| H200 | $7.99 |
| B200 | $15.82 |

75 GPU families on that day, 92 across the whole file. Live prices change during the day; for the current price of each configuration use `https://apidly.com/pricing.json`.

## How the numbers are produced

Each day the lowest listed hourly price of every single-GPU configuration is recorded per GPU family. Method and limits: [apidly.com/about/methodology](https://apidly.com/about/methodology).

## Licence and citation

Data: CC BY 4.0 (attribute "APIDLY LTD, apidly.com"). Scripts: Apache-2.0. See `CITATION.cff`.

Related: [GPU benchmarks dataset](https://github.com/apidly-ltd/apidly-gpu-benchmarks).
