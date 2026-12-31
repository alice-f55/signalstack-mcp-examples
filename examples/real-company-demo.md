# 1-Minute Real-Company Demo: `linear.app`

Live output captured on **2026-12-31** by calling both **SignalStack Labs** Streamable HTTP MCP endpoints back-to-back (~11 seconds total runtime, zero local scrapers or browser dependencies).

## Step 1 — `get_hiring_signals` (`ats-hiring-radar-mcp`)

**Endpoint**: `https://signalstack-labs--ats-hiring-radar-mcp.apify.actor/mcp`  
**Tool**: `get_hiring_signals`  
**Arguments**: `{"company": "linear", "domain": "linear.app", "maxJobs": 5}`

```json
{
  "company": "linear",
  "atsPlatform": "ashby",
  "boardUrl": "https://jobs.ashbyhq.com/linear",
  "analyzedAt": "2026-12-31T13:02:09.758Z",
  "totalOpenRoles": 31,
  "recentRoles7d": 1,
  "recentRoles30d": 7,
  "remoteRatio": 0.9,
  "salaryTransparencyRatio": 0.35,
  "workplaceBreakdown": { "remote": 28, "hybrid": 3, "onsite": 0, "unknown": 0 },
  "topDepartments": [
    { "department": "GTM", "count": 17, "share": 0.55 },
    { "department": "Product", "count": 13, "share": 0.42 },
    { "department": "Operations", "count": 1, "share": 0.03 }
  ],
  "hiringVelocitySignal": "moderate",
  "keyBuyingSignals": [
    "Scaling Sales/GTM",
    "Investing in Product & Design",
    "Expanding Enterprise Ops",
    "Growing Customer Success & Support",
    "Hiring AI/ML Engineers",
    "Remote-First Distributed Hiring"
  ]
}
```

## Step 2 — `enrich_b2b_domain` (`b2b-domain-intel-mcp`)

**Endpoint**: `https://signalstack-labs--b2b-domain-intel-mcp.apify.actor/mcp`  
**Tool**: `enrich_b2b_domain`  
**Arguments**: `{"domain": "linear.app"}`

```json
{
  "domain": "linear.app",
  "httpStatus": 200,
  "aiReadinessScore": 65,
  "aiReadinessGrade": "C",
  "hasLlmsTxt": true,
  "techCount": 18,
  "topTechnologies": [
    "Next.js",
    "Stripe",
    "Cloudflare",
    "Google Cloud / GFE",
    "Google Workspace",
    "Amazon SES",
    "Postmark",
    "HubSpot Email",
    "SPF Configured",
    "DMARC Configured",
    "OpenAI",
    "DocuSign"
  ],
  "primaryEmails": ["hello@linear.app"],
  "socialLinks": {
    "twitter": "https://x.com/linear",
    "github": "https://github.com/linear",
    "youtube": "https://www.youtube.com/@linear"
  },
  "keyPages": {
    "pricingUrl": "https://linear.app/pricing",
    "careersUrl": "https://linear.app/careers",
    "contactUrl": "https://linear.app/contact",
    "changelogUrl": "https://linear.app/changelog",
    "docsUrl": "https://linear.app/docs",
    "securityUrl": "https://linear.app/security"
  }
}
```

## What an AI Agent or Sales Workflow Can Do in 10 Seconds

1. **Account Prioritization**: `linear.app` is actively scaling GTM (55% of open roles, including Solutions Engineer & Deal Desk) and remote-first (90%).
2. **Tech & Email Stack Context**: Runs on Next.js + Stripe + Cloudflare + HubSpot Email + OpenAI + DocuSign with SPF/DMARC configured.
3. **GEO / AI-Readiness Hook**: Publishes `llms.txt` (`hasLlmsTxt: true`), scoring `65/100 (Grade C)` — immediate, concrete outbound personalization angle.

## Try It Yourself

- **Run via Apify / MCP**: See [README.md](../README.md) for Claude Desktop, Cursor, Python, Node.js, and cURL setups.
- **Turnkey n8n Workflows**:
  - [B2B Hiring-Intent Outbound Engine ($19)](https://ko-fi.com/s/508419d490)
  - [B2B Lead Enrichment & GEO Sales Brief Generator ($15)](https://ko-fi.com/s/267feaaac9)
