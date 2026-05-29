# HW01-A: Dockerized Airbnb Ops Package

A minimal production-like data pipeline for Airbnb listings.

## What it does

1. Reads raw Airbnb listings and neighbourhood segments.
2. Removes PII (`host_name`, `host_id` → stable hash).
3. Builds a neighbourhood-level statistical summary.
4. Validates the output (schema, values, no PII leaks).
5. Exports:
   - `data/processed/airbnb_neighbourhood_summary.csv`
   - `reports/hw01_a_run_report.md`

## Quick Start (Local)

```bash
# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies and the package
pip install -e .

# Run the pipeline
airbnb-ops run
```

## Docker

```bash
docker compose build
docker compose run --rm airbnb-ops
```

## DVC

```bash
# If DVC is installed
dvc repro
```
