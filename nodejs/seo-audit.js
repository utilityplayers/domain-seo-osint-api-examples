#!/usr/bin/env node
import { request, docsUrl } from "./_rapidapi.js";

const target = process.argv[2];
const mode = (process.argv.find((a) => a.startsWith("--mode=")) || "--mode=audit").slice(7);
if (!target) {
  console.error("Usage: node seo-audit.js <url-or-domain> [--mode=audit|sitemap|headings-links]");
  process.exit(1);
}
let data;
if (mode === "sitemap") {
  let domain = target;
  if (target.startsWith("http")) domain = new URL(target).hostname;
  data = await request("seoAudit", "GET", "/v1/sitemap", { query: { domain } });
} else {
  const url = target.startsWith("http") ? target : `https://${target}`;
  const path = mode === "headings-links" ? "/v1/headings-links" : "/v1/audit";
  data = await request("seoAudit", "GET", path, { query: { url } });
}
console.log(JSON.stringify(data, null, 2));
console.error("API docs:", docsUrl("seoAudit"));
