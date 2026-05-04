from __future__ import annotations
import os
import sys
from pathlib import Path
import urllib.request
import urllib.parse
import urllib.error
import json

API_BASE = "https://api.chatwork.com/v2"


def load_token() -> str:
    token = os.environ.get("CHATWORK_API_TOKEN")
    if token:
        return token
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            if line.startswith("CHATWORK_API_TOKEN="):
                return line.split("=", 1)[1].strip()
    print("ERROR: CHATWORK_API_TOKEN not set. Copy .env.example to .env and fill it.", file=sys.stderr)
    sys.exit(1)


def request(method: str, path: str, params: dict | None = None, body: dict | None = None):
    token = load_token()
    url = f"{API_BASE}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    data = urllib.parse.urlencode(body).encode() if body else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("X-ChatWorkToken", token)
    try:
        with urllib.request.urlopen(req) as res:
            raw = res.read().decode()
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode()}", file=sys.stderr)
        sys.exit(1)
