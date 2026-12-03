#!/usr/bin/env node
import { request, docsUrl } from "./_rapidapi.js";

const emails = process.argv.slice(2).filter((a) => !a.startsWith("--"));
if (!emails.length) {
  console.error("Usage: node verify-email.js <email> [email...]");
  process.exit(1);
}
const data =
  emails.length === 1
    ? await request("contactVerifier", "GET", "/v1/verify-email", { query: { email: emails[0] } })
    : await request("contactVerifier", "POST", "/v1/verify-emails", { body: { emails } });
console.log(JSON.stringify(data, null, 2));
console.error("API docs:", docsUrl("contactVerifier"));
