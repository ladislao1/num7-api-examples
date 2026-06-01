#!/usr/bin/env bash
set -euo pipefail

PHONE="${1:-+79261234567}"

echo "Demo lookup without API key:"
curl -sS "https://num7.ru/v1/demo?phone=${PHONE}"
echo

if [[ -n "${NUM7_API_KEY:-}" ]]; then
  echo "Authorized lookup:"
  curl -sS "https://num7.ru/v1/lookup?phone=${PHONE}" \
    -H "X-API-Key: ${NUM7_API_KEY}"
  echo
else
  echo "Set NUM7_API_KEY to call /v1/lookup."
fi

