// Zero-dependency Node.js 18+ quickstart for SignalStack Labs Apify Actors & Standby MCP.

const TOKEN = (process.env.APIFY_TOKEN || "").trim();
if (!TOKEN) {
  console.error("Error: set APIFY_TOKEN environment variable first.");
  process.exit(1);
}

const headers = {
  Authorization: `Bearer ${TOKEN}`,
  "Content-Type": "application/json",
};

async function main() {
  console.log("1) Checking Standby MCP /health endpoints...");
  for (const [name, url] of [
    ["ats-hiring-radar-mcp", "https://signalstack-labs--ats-hiring-radar-mcp.apify.actor/health"],
    ["b2b-domain-intel-mcp", "https://signalstack-labs--b2b-domain-intel-mcp.apify.actor/health"],
  ]) {
    const res = await fetch(url, { headers });
    const data = await res.json();
    console.log(`   ${name}: HTTP ${res.status} tools=${JSON.stringify(data.tools)}`);
  }

  console.log("\n2) Running ATS Hiring Radar sync call...");
  const runRes = await fetch(
    "https://api.apify.com/v2/acts/signalstack_labs~ats-hiring-radar-mcp/run-sync-get-dataset-items",
    {
      method: "POST",
      headers,
      body: JSON.stringify({ companies: ["linear.app"], maxJobsPerCompany: 5 }),
    },
  );
  const items = await runRes.json();
  console.log(`   HTTP ${runRes.status}, returned ${Array.isArray(items) ? items.length : 0} job listing(s).`);
  if (Array.isArray(items) && items.length > 0) {
    const sample = items[0];
    console.log(
      `   Sample: "${sample.title}" (${sample.ats || "unknown"}) | intentScore=${sample.intentScore ?? "n/a"} | tech=${JSON.stringify((sample.extractedTechStack || []).slice(0, 5))}`,
    );
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
