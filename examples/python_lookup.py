"""Minimal num7 API client example.

Usage:
    NUM7_API_KEY=your_key python examples/python_lookup.py +79261234567
"""

from __future__ import annotations

import os
import sys
import urllib.parse
import urllib.request


BASE_URL = "https://num7.ru"


def get_json(path: str, *, api_key: str | None = None) -> str:
    request = urllib.request.Request(BASE_URL + path)
    if api_key:
        request.add_header("X-API-Key", api_key)
    with urllib.request.urlopen(request, timeout=10) as response:
        return response.read().decode("utf-8")


def main() -> None:
    phone = sys.argv[1] if len(sys.argv) > 1 else "+79261234567"
    encoded_phone = urllib.parse.quote(phone)
    api_key = os.getenv("NUM7_API_KEY")

    if api_key:
        payload = get_json(f"/v1/lookup?phone={encoded_phone}", api_key=api_key)
    else:
        payload = get_json(f"/v1/demo?phone={encoded_phone}")

    print(payload)


if __name__ == "__main__":
    main()

