# SignalStack MCP Examples

Production-ready MCP (Model Context Protocol) configurations and minimal REST/MCP client examples for **SignalStack Labs** Apify Actors:

1. **[Multi-ATS Jobs & Hiring Signals API + MCP Server](https://apify.com/signalstack_labs/ats-hiring-radar-mcp)** (`signalstack_labs/ats-hiring-radar-mcp` · v1.0.2)
   - Auto-detects public ATS boards across **Greenhouse, Lever, Ashby, Workable, SmartRecruiters, and Recruitee**.
   - Extracts normalized job listings with **buying-intent scoring (`intentScore`)**, **`signalEvidence`**, **`extractedTechStack`**, and hiring velocity / department expansion signals.
   - **MCP Endpoint**: `https://signalstack-labs--ats-hiring-radar-mcp.apify.actor/mcp`
   - **MCP Tools**: `detect_company_ats`, `search_ats_jobs`, `get_hiring_signals`
   - **Pricing**: Pay-Per-Event from `$0.002` / normalized job listing (`$0.005` / MCP tool call; tiered volume discounts; empty boards and errors are free).

2. **[B2B Domain Intel: Contacts, Tech Stack & GEO Audit + MCP](https://apify.com/signalstack_labs/b2b-domain-intel-mcp)** (`signalstack_labs/b2b-domain-intel-mcp` · v1.0.3)
   - Enriches any B2B domain with public contacts, 7 key pages, **170+ tech stack fingerprints + DNS TXT SaaS detection**, **`companyProfile`**, **`businessModelSignals`**, **`detectedAts`**, DNS MX/DMARC records, and a `0-100` AI-Readiness (`llms.txt` / GEO) audit.
   - **MCP Endpoint**: `https://signalstack-labs--b2b-domain-intel-mcp.apify.actor/mcp`
   - **MCP Tools**: `enrich_b2b_domain`, `audit_ai_readiness`, `detect_tech_stack`
   - **Pricing**: Pay-Per-Event from `$0.004` / enriched domain (`$0.006` / MCP tool call; tiered volume discounts; failed/WAF-blocked domains are free).

---

## Prerequisites

1. Create a free Apify account and copy your personal API token from **Apify Console -> Settings -> Integrations -> API tokens**.
2. Export it in your shell before running examples:

```bash
export APIFY_TOKEN="apify_api_your_token_here"
```

---

## 1. Claude Desktop Setup

Copy [configs/claude_desktop_config.json](configs/claude_desktop_config.json) into your Claude Desktop config file (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS, or `%APPDATA%\Claude\claude_desktop_config.json` on Windows) and replace `YOUR_APIFY_TOKEN`:

```json
{
  "mcpServers": {
    "signalstack-ats-hiring-radar": {
      "url": "https://signalstack-labs--ats-hiring-radar-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    },
    "signalstack-b2b-domain-intel": {
      "url": "https://signalstack-labs--b2b-domain-intel-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Example Prompts in Claude / Cursor

- *"Use `detect_company_ats` and `get_hiring_signals` on `stripe.com`, `linear.app`, and `vercel.com` to summarize which teams are hiring fastest this week."*
- *"Run `audit_ai_readiness` on `apify.com` and `n8n.io`, then list the top 3 concrete fixes to improve their `llms.txt` and GEO score."*
- *"Use `enrich_b2b_domain` on `posthog.com` to inspect its tech stack, email security (MX/DMARC), and public contact channels."*

---

## 2. Cursor & VS Code Setup

Save [configs/cursor_mcp.json](configs/cursor_mcp.json) as `.cursor/mcp.json` in your workspace (or user settings) and set your Apify token. Both servers expose Streamable HTTP MCP at `/mcp` and a health check at `/health`.

---

## 3. Minimal Python & Node.js Examples (Zero External Dependencies)

### Python 3

```bash
export APIFY_TOKEN="apify_api_your_token_here"
python3 examples/python_quickstart.py
```

### Node.js (18+)

```bash
export APIFY_TOKEN="apify_api_your_token_here"
node examples/node_quickstart.mjs
```

### cURL Smoke Test (Zero Runtime Dependencies)

Verify both Standby `/health` and Streamable HTTP `/mcp` (`tools/list`) endpoints directly from your shell:

```bash
export APIFY_TOKEN="apify_api_your_token_here"
bash examples/curl_smoke_test.sh
```

### 1-Minute Real-Company End-to-End Output

See [examples/real-company-demo.md](examples/real-company-demo.md) for a real, verified back-to-back MCP run against `linear.app` (Ashby 31 open roles, 55% GTM hiring surge, 18 detected technologies, and `65/100` GEO / `llms.txt` audit captured in ~11 seconds).

---

## 4. n8n Integration

In any **n8n** workflow, add an **HTTP Request** node pointing to Apify's synchronous dataset endpoint:

- **Method**: `POST`
- **URL (ATS Hiring Radar)**: `https://api.apify.com/v2/acts/signalstack_labs~ats-hiring-radar-mcp/run-sync-get-dataset-items`
- **URL (B2B Domain Intel)**: `https://api.apify.com/v2/acts/signalstack_labs~b2b-domain-intel-mcp/run-sync-get-dataset-items`
- **Header**: `Authorization: Bearer {{ $env.APIFY_TOKEN }}`
- **JSON Body (ATS example)**:
  ```json
  {
    "companies": ["stripe.com", "linear.app"],
    "maxJobsPerCompany": 15
  }
  ```
- **JSON Body (B2B Domain Intel example)**:
  ```json
  {
    "domains": ["apify.com", "n8n.io"],
    "includeGeoAudit": true
  }
  ```

### Ready-to-Import Production n8n Workflows (SignalStack Labs)

Want turnkey, production-hardened n8n v1.x workflows (with batching, pre-enrichment deduplication, structured AI output parsing, Gmail/HubSpot/Slack routing, and Error Trigger alerting) pre-wired to these Apify Actors?

- **[B2B Hiring-Intent Outbound Engine ($19)](https://ko-fi.com/s/508419d490)** — 24 official n8n nodes + 15-min Setup Guide. Batched multi-ATS hiring surge radar -> structured AI ICP scoring -> human-in-the-loop Gmail Drafts + Slack daily rollup.
- **[B2B Lead Enrichment & GEO Sales Brief Generator ($15)](https://ko-fi.com/s/267feaaac9)** — 22 official n8n nodes + 15-min Setup Guide. Webhook/Sheets intake -> pre-Apify dedup + freemail guard -> 172+ tech stack & live GEO audit -> synchronous HTTP 200 JSON reply + HubSpot & Slack Hot Tier 1 Deal Briefs.

---

## 5. Sample Output Schemas

### ATS Hiring Radar (`ats-hiring-radar-mcp` v1.0.2)

```json
{
  "company": "linear.app",
  "ats": "ashby",
  "title": "Senior Product Engineer",
  "department": "Engineering",
  "location": "Remote (US/EU)",
  "intentScore": 78,
  "signalEvidence": ["ai-ml-expansion", "senior-engineering-hire"],
  "extractedTechStack": ["TypeScript", "React", "GraphQL", "PostgreSQL"],
  "jobUrl": "https://jobs.ashbyhq.com/linear/..."
}
```

### B2B Domain Intel & GEO Audit (`b2b-domain-intel-mcp` v1.0.3)

```json
{
  "domain": "apify.com",
  "companyProfile": {
    "title": "Apify: Full-stack web scraping and data extraction platform",
    "hasPricingPage": true,
    "hasDocsPage": true
  },
  "detectedAts": ["greenhouse"],
  "businessModelSignals": ["saas", "usage-based-pricing", "self-serve-signup"],
  "techStack": ["Cloudflare", "Next.js", "HubSpot", "Stripe"],
  "geoAudit": {
    "score": 85,
    "hasLlmsTxt": true,
    "hasRobotsTxt": true,
    "hasStructuredData": true
  }
}
```

---

## License

MIT License - SignalStack Labs.
