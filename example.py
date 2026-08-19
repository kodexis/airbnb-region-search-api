#!/usr/bin/env python3

import os
import requests

API_KEY = os.getenv("KODEXIS_API_KEY")

if not API_KEY:
    raise SystemExit(
        "Set KODEXIS_API_KEY before running this example."
    )

# Example Kodexis API request.
#
# Replace the endpoint path below with the exact endpoint
# available in your Kodexis account.

url = "https://app.kodexis.store/login"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Accept": "application/json",
}

response = requests.get(
    url,
    headers=headers,
    timeout=30,
)

print("HTTP status:", response.status_code)

try:
    print(response.json())
except ValueError:
    print(response.text)
