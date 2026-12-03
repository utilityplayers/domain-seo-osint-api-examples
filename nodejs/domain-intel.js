#!/usr/bin/env node
import { request, docsUrl } from "./_rapidapi.js";

const domain = process.argv[2];
const mode = (process.argv.find((a) => a.startsWith("--mode=")) || "--mode=full-report").slice(7);
if (!domain) {
  console.error("Usage: node domain-intel.js <domain-or-url> [--mode=full-report|rdap|dns|tech-stack]");
  process.exit(1);
}
let data;
if (mode === "rdap") data = await request("domainIntel", "GET", "/v1/rdap", { query: { domain } });
else if (mode === "dns") data = await request("domainIntel", "GET", "/v1/dns", { query: { domain } });
else if (mode === "tech-stack") {
  const url = domain.startsWith("http") ? domain : `https://${domain}`;
  data = await request("domainIntel", "GET", "/v1/tech-stack", { query: { url } });
} else {
  data = await request("domainIntel", "GET", "/v1/full-report", { query: { domain } });
}
console.log(JSON.stringify(data, null, 2));
console.error("API docs:", docsUrl("domainIntel"));
