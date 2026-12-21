#!/usr/bin/env python3
"""Zero-dependency Python 3 quickstart for SignalStack Labs Apify Actors & Standby MCP."""

from __future__ import annotations

import json
import os
import sys
import urllib.request

TOKEN = os.environ.get("APIFY_TOKEN", "").strip()
if not TOKEN:
    print("Error: set APIFY_TOKEN environment variable first.", file=sys.stderr)
    sys.exit(1)

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "SignalStackExamples/1.0",
}


def http_json(url: str, payload: dict | None = None) -> dict | list:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=HEADERS, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    print("1) Checking Standby MCP /health endpoints...")
    for name, url in [
        ("ats-hiring-radar-mcp", "https://signalstack-labs--ats-hiring-radar-mcp.apify.actor/health"),
        ("b2b-domain-intel-mcp", "https://signalstack-labs--b2b-domain-intel-mcp.apify.actor/health"),
    ]:
        health = http_json(url)
        print(f"   {name}: status={health.get('status')} tools={health.get('tools')}")

    print("\n2) Running B2B Domain Intel sync call on apify.com...")
    items = http_json(
        "https://api.apify.com/v2/acts/signalstack_labs~b2b-domain-intel-mcp/run-sync-get-dataset-items",
        payload={"domains": ["apify.com"], "includeGeoAudit": True},
    )
    print(f"   Returned {len(items)} item(s).")
    if items:
        first = items[0]
        geo = first.get("geoAudit") or {}
        tech = first.get("techStack") or []
        signals = first.get("businessModelSignals") or []
        ats = first.get("detectedAts") or []
        print(
            f"   Domain: {first.get('domain')} | GEO Score: {geo.get('score')} "
            f"| Tech Stack: {len(tech)} detected | ATS: {ats} | Signals: {signals[:4]}"
        )


if __name__ == "__main__":
    main()
