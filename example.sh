#!/usr/bin/env bash

set -euo pipefail

: "${KODEXIS_API_KEY:?Set KODEXIS_API_KEY first}"

curl --fail-with-body \
  "https://app.kodexis.store/login" \
  -H "Authorization: Bearer $KODEXIS_API_KEY" \
  -H "Accept: application/json"
