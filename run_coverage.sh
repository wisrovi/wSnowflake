#!/bin/bash
set -e

echo "=== Running coverage analysis for wSnowflake ==="
PYTHONPATH=src pytest --cov=wSnowflake --cov-report=term-missing test/unit/test_forensic.py
