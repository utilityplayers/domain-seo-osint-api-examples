# Domain SEO & OSINT API Examples

Python, Node.js, and cURL starters for **live domain intelligence** and **on-page SEO audits**: official RDAP/WHOIS, DNS (A/AAAA/MX/TXT/NS/CNAME/CAA) with SPF/DMARC and mail-provider detection, web tech-stack fingerprinting, security-header grades, sitemap discovery, and zero-latency email MX/SPF/DMARC verification.

Sister toolkit (YouTube transcripts, web-to-Markdown for RAG, n8n workflows): [llm-web-scraping-n8n-toolkit](https://github.com/utilityplayers/llm-web-scraping-n8n-toolkit).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![RapidAPI](https://img.shields.io/badge/RapidAPI-free%20tier-00B8A9.svg)](#get-your-free-rapidapi-key)
[![Apify](https://img.shields.io/badge/Apify-Store-76d813.svg)](https://apify.com/toolman98/website-contact-email-verifier)
[![OSINT](https://img.shields.io/badge/use-OSINT%20%2F%20SEO%20%2F%20B2B-111.svg)](#endpoint-reference-do-not-guess)

## APIs covered

| API | RapidAPI listing (subscribe) | Apify Store (no-code) | Gateway host | Endpoints |
| --- | --- | --- | --- | --- |
| Domain WHOIS RDAP, DNS & Tech Stack API | [Subscribe](https://rapidapi.com/toolman98-toolman98-default/api/domain-whois-rdap-dns-tech-stack-api) · [Pricing](https://rapidapi.com/toolman98-toolman98-default/api/domain-whois-rdap-dns-tech-stack-api/pricing) | — (RapidAPI only; no Store Actor) | `domain-whois-rdap-dns-tech-stack-api.p.rapidapi.com` | `GET /v1/rdap`, `GET /v1/dns`, `GET /v1/tech-stack`, `GET /v1/full-report` |
| Website SEO, Meta, Sitemap & Audit API | [Subscribe](https://rapidapi.com/toolman98-toolman98-default/api/website-seo-meta-sitemap-audit-api) · [Pricing](https://rapidapi.com/toolman98-toolman98-default/api/website-seo-meta-sitemap-audit-api/pricing) | — (RapidAPI only; no Store Actor) | `website-seo-meta-sitemap-audit-api.p.rapidapi.com` | `GET /v1/audit`, `GET /v1/sitemap`, `GET /v1/headings-links` |
| Website Contact Extractor & Email Verifier API | [Subscribe](https://rapidapi.com/toolman98-toolman98-default/api/website-contact-extractor-email-verifier-api) · [Pricing](https://rapidapi.com/toolman98-toolman98-default/api/website-contact-extractor-email-verifier-api/pricing) | [Store](https://apify.com/toolman98/website-contact-email-verifier) — **$0.0008 / domain** + **$0.0004 / email** | `website-contact-extractor-email-verifier-api.p.rapidapi.com` | `GET /v1/verify-email`, `POST /v1/verify-emails` (max 50) |

## Get your free RapidAPI key

1. Open a **Subscribe** link in the table above (or its Pricing page) and subscribe to the **Basic (free)** plan.
2. Copy `X-RapidAPI-Key` from the RapidAPI dashboard.
3. `cp .env.example .env` and paste the key. **Never commit `.env`.**

```bash
export RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY
```

## 10-second curl

After the key is in your shell, pull a live RDAP/WHOIS record:

```bash
curl -sS "https://domain-whois-rdap-dns-tech-stack-api.p.rapidapi.com/v1/rdap?domain=cloudflare.com" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: domain-whois-rdap-dns-tech-stack-api.p.rapidapi.com"
```

SEO audit, sitemap, tech-stack, and email verification one-liners are in [`curl/examples.sh`](curl/examples.sh).

## No-code on Apify Store

Email and website-contact enrichment also has a no-code entry on Apify Store: [Website Contact Extractor & Email Verifier](https://apify.com/toolman98/website-contact-email-verifier) (console: [LUG8CASNaBpWBmoK3](https://console.apify.com/actors/LUG8CASNaBpWBmoK3)). Week-1 icebreaker pricing is **$0.0008 per domain** + **$0.0004 per email** (plus the platform start fee). Domain WHOIS/RDAP and SEO Audit stay on RapidAPI — there is no Store Actor for those two listings.

Optional Actor curl (uses an [Apify API token](https://console.apify.com/settings/integrations), never commit it):

```bash
curl -sS "https://api.apify.com/v2/acts/toolman98~website-contact-email-verifier/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls":[{"url":"https://apify.com"}],"emails":["hello@apify.com"],"verifyEmails":true}'
```

### Updating RapidAPI Hub links (one-line replace)

```jsonc
// config/rapidapi.json
"ownerSlug": "toolman98-toolman98-default"
```

The live Hub owner slug is `toolman98-toolman98-default`. Gateway hosts (`*.p.rapidapi.com`) do not include the owner slug. If the Hub path ever moves again, search-and-replace that single `ownerSlug` value. Override at runtime with `RAPIDAPI_OWNER_SLUG` if needed.

## Architecture

```mermaid
flowchart TB
  CLI[Python / Node / cURL starters]
  GW[RapidAPI Gateway<br/>X-RapidAPI-Key]
  subgraph Origin["Cloudflare Workers"]
    DI[Domain Intel Worker]
    SEO[SEO Audit Worker]
    CV[Contact Verifier Worker]
  end
  RDAP[Official RDAP / WHOIS]
  DoH[Cloudflare DNS-over-HTTPS]
  WEB[Public website HTML + headers]
  CLI --> GW --> DI & SEO & CV
  DI --> RDAP
  DI --> DoH
  DI --> WEB
  SEO --> WEB
  CV --> DoH
```

## Quickstart

Python 3.9+ (standard library only) or Node.js 18+.

```bash
cp .env.example .env

# Combined RDAP + DNS + tech stack + redirect chain
python3 python/domain_full_report.py cloudflare.com
# python3 python/domain_full_report.py cloudflare.com --mode rdap
# python3 python/domain_full_report.py cloudflare.com --mode dns
# python3 python/domain_full_report.py https://github.com --mode tech-stack

# On-page SEO score 0-100 with A-F grade
python3 python/seo_audit.py https://www.cloudflare.com
# python3 python/seo_audit.py cloudflare.com --mode sitemap
# python3 python/seo_audit.py https://www.iana.org/domains/reserved --mode headings-links

# Zero-latency email risk score (single or bulk, max 50)
python3 python/verify_email.py hello@apify.com
python3 python/verify_email.py hello@apify.com not-an-email
```

Node equivalents are in [`nodejs/`](nodejs/). cURL one-liners: [`curl/examples.sh`](curl/examples.sh).

## Endpoint reference (do not guess)

Parameters and field names are taken from the production OpenAPI documents and Worker implementations.

### Domain WHOIS RDAP, DNS & Tech Stack API

| Method | Path | Parameters | What you get |
| --- | --- | --- | --- |
| `GET` | `/v1/rdap` | **Required** `domain` | Live RDAP: `registrar`, `registrarIanaId`, `createdDate`, `updatedDate`, `expirationDate`, `domainAgeDays`, `daysUntilExpiry`, `status`, `nameservers`, `dnssec`, `source`. |
| `GET` | `/v1/dns` | **Required** `domain` | `records` for `A`, `AAAA`, `MX`, `TXT`, `NS`, `CNAME`, `CAA`, plus `spf`, `dmarc`, `hasSpf`, `hasDmarc`, `mailProvider` (Google Workspace, Microsoft 365, Cloudflare, Proton, Zoho, or Custom / Other). Resolution uses Cloudflare DNS-over-HTTPS. |
| `GET` | `/v1/tech-stack` | **Required** `url` | `technologies`, `categories`, `count`, `server`, `poweredBy`, `securityHeaders` (`score`, `grade`, `checks`, `headers`). |
| `GET` | `/v1/full-report` | **Required** `domain` | Combined `rdap`, `dns`, `http` (`url`, `status`, `responseTimeMs`, `server`, `poweredBy`), `redirectChain[]` (`url`, `status`, `location`, `ms`), `techStack`, `securityHeaders`. |

### Website SEO, Meta, Sitemap & Audit API

| Method | Path | Parameters | What you get |
| --- | --- | --- | --- |
| `GET` | `/v1/audit` | **Required** `url` | `seoScore` (0–100), `grade` (A–F), `issues`, title / meta description length, `canonical`, `robots`, `viewport`, `language`, heading counts, `wordCount`, image alt coverage, internal vs external vs nofollow links, Open Graph, Twitter Card, JSON-LD types, `https`, `responseTimeMs`. |
| `GET` | `/v1/sitemap` | **Required** `domain` | `robotsTxt` (found, crawlDelay, sitemapDeclarations, rules) plus fetched `sitemaps[]`, `urlCount`, and `sampleUrls`. |
| `GET` | `/v1/headings-links` | **Required** `url` | `headings[]` (`level`, `text`, `id`), `headingCounts`, and `links.counts` plus internal / external / nofollow inventories. |

### Email verification (Contact Verifier)

| Method | Path | Parameters |
| --- | --- | --- |
| `GET` | `/v1/verify-email` | **Required** `email` |
| `POST` | `/v1/verify-emails` | JSON `{ "emails": [ ... ] }` — **maximum 50** addresses. Response: `success`, `count`, `results[]`. |

Each `EmailVerification` object includes `syntaxValid`, `isFreeProvider`, `isDisposable`, `isRoleBased`, `hasMx`, `mxRecords`, `hasARecord`, `hasSpf`, `hasDmarc`, `deliverability` (`deliverable` \| `risky` \| `undeliverable`), `confidenceScore` (0–100), and `reasons`. This is **zero-latency DNS/MX/SPF/DMARC and role/disposable risk scoring**, not an SMTP port-25 mailbox ping.

`GET /health` and `GET /openapi.json` are public on the origin Workers.

## Sample responses

Abridged JSON from the **2026-12-03 (Asia/Shanghai)** production smoke tests lives in [`examples/`](examples/). Nested arrays such as full nameserver lists, TXT records, and per-issue audit text are omitted where they were not captured in the smoke log; **field names match the live API**.

| File | Source smoke test |
| --- | --- |
| [`examples/rdap-sample.json`](examples/rdap-sample.json) | `GET /v1/rdap?domain=cloudflare.com` — registrar Cloudflare, Inc., created 2009-02-17, DNSSEC true, age 6497 days at test time |
| [`examples/dns-sample.json`](examples/dns-sample.json) | `GET /v1/dns?domain=cloudflare.com` — A records, MX, `hasSpf` / `hasDmarc` true |
| [`examples/tech-stack-sample.json`](examples/tech-stack-sample.json) | `GET /v1/tech-stack?url=https://github.com` — 4 technologies, security grade B / score 80 |
| [`examples/full-report-sample.json`](examples/full-report-sample.json) | `GET /v1/full-report?domain=cloudflare.com` — 7 technologies, security grade A, final URL `https://www.cloudflare.com/` |
| [`examples/seo-audit-sample.json`](examples/seo-audit-sample.json) | `GET /v1/audit?url=https://www.cloudflare.com` — score 92, grade A, 1030 words |
| [`examples/sitemap-sample.json`](examples/sitemap-sample.json) | `GET /v1/sitemap?domain=cloudflare.com` — 947 sitemap URLs |
| [`examples/headings-links-sample.json`](examples/headings-links-sample.json) | `GET /v1/headings-links` on IANA reserved domains — heading outline + 7 links |
| [`examples/verify-email-sample.json`](examples/verify-email-sample.json) | `GET /v1/verify-email?email=hello@apify.com` — `risky`, score 80, MX/SPF/DMARC true, disposable false |

## Safety

No API keys or proxy secrets are stored in this repository. Call the RapidAPI gateway with `X-RapidAPI-Key` / `X-RapidAPI-Host`. Do not point these starters at the origin Workers (they expect the RapidAPI proxy secret, which is never shipped here).

## License

MIT. See [LICENSE](LICENSE).
