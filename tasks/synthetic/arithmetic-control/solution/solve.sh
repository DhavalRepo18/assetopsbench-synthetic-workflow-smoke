#!/bin/bash
set -euo pipefail
mkdir -p /app/output
python3 -c 'import json; json.dump({"sum": 2+4}, open("/app/output/answer.json", "w"))'
