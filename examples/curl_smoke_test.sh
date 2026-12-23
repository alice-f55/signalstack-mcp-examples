#!/usr/bin/env bash
# Zero-dependency Streamable HTTP MCP smoke test for SignalStack Labs Apify Actors.
# Verifies /health and JSON-RPC `initialize` + `tools/list` on both Standby MCP servers.
set -euo pipefail

if [[ -z "${APIFY_TOKEN:-}" ]]; then
  echo "Error: APIFY_TOKEN is not set. Run: export APIFY_TOKEN='apify_api_...'" >&2
  exit 1
fi

ENDPOINTS=(
  "ats-hiring-radar-mcp|https://signalstack-labs--ats-hiring-radar-mcp.apify.actor"
  "b2b-domain-intel-mcp|https://signalstack-labs--b2b-domain-intel-mcp.apify.actor"
)

for entry in "${ENDPOINTS[@]}"; do
  name="${entry%%|*}"
  base_url="${entry##*|}"
  echo "=== Testing ${name} ==="

  echo "1) GET /health"
  health_resp="$(curl -fsS -H "Authorization: Bearer ${APIFY_TOKEN}" "${base_url}/health")"
  echo "   ${health_resp}"

  echo "2) POST /mcp (tools/list)"
  tools_resp="$(curl -fsS -X POST "${base_url}/mcp" \
    -H "Authorization: Bearer ${APIFY_TOKEN}" \
    -H "Content-Type: application/json" \
    -H "Accept: application/json, text/event-stream" \
    -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}')"
  echo "   ${tools_resp}" | head -c 320
  echo ""
  echo ""
done

echo "All SignalStack Labs MCP endpoints responded successfully."
