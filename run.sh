
#!/usr/bin/env bash
set -euo pipefail

# Usage:
# 1) Serve baseline pages, collect descriptors
# 2) Serve changed pages, attempt repair recommendations
# Requires: python, robotframework, SeleniumLibrary, Chrome + chromedriver


python ./tests/robot/resources/create_db.py
echo "Database initialization completed."

ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"

# Ensure reports directory exists
mkdir -p reports

# ensure we kill any background servers on exit
SERVER1=""
SERVER2=""
cleanup() {
  [[ -n "${SERVER1}" ]] && kill "${SERVER1}" 2>/dev/null || true
  [[ -n "${SERVER2}" ]] && kill "${SERVER2}" 2>/dev/null || true
}
trap cleanup EXIT

# ---- Baseline: start HTTP server on :8000 and run baseline suite ----
pushd demo-pages/v1 >/dev/null
python -m http.server 8000 &
SERVER1=$!
popd >/dev/null
sleep 1  # simple wait; replace with a port check if needed

# Baseline robot run (collect descriptors)
robot \
  --variable BASE_URL:http://localhost:8000 \
  --output reports/baseline_output.xml \
  tests/robot/baseline

# stop baseline server
kill "${SERVER1}" || true
SERVER1=""

# ---- Changed: start HTTP server on :8001 and re-run tests, new report ----
# Start HTTP server for changed pages
pushd demo-pages/v2 >/dev/null
python -m http.server 8001 &
SERVER2=$!
popd >/dev/null
sleep 1  # simple wait; replace with a port check if needed

# Changed robot run (recommend repairs) — re-run on server 2 and write a new report
robot \
  --variable BASE_URL:http://localhost:8001 \
  --output reports/changed_output.xml \
  tests/robot/baseline

# stop changed server
kill "${SERVER2}" || true
SERVER2=""

echo "Done. See reports/ for descriptors and repair reports."
