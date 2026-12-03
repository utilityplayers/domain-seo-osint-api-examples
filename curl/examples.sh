#!/usr/bin/env bash
# cURL examples for Domain Intel, SEO Audit, and email verification.
# Usage:
#   export RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY
#   ./curl/examples.sh
set -euo pipefail

if [[ -z "${RAPIDAPI_KEY:-}" || "${RAPIDAPI_KEY}" == "YOUR_RAPIDAPI_KEY" ]]; then
  echo "Set RAPIDAPI_KEY first (see .env.example)." >&2
  exit 1
fi

DI_HOST="domain-whois-rdap-dns-tech-stack-api.p.rapidapi.com"
SEO_HOST="website-seo-meta-sitemap-audit-api.p.rapidapi.com"
CV_HOST="website-contact-extractor-email-verifier-api.p.rapidapi.com"

echo "== GET /v1/rdap =="
curl -sS "https://${DI_HOST}/v1/rdap?domain=cloudflare.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${DI_HOST}" | python3 -m json.tool | head -n 40

echo
echo "== GET /v1/dns =="
curl -sS "https://${DI_HOST}/v1/dns?domain=cloudflare.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${DI_HOST}" | python3 -m json.tool | head -n 40

echo
echo "== GET /v1/tech-stack =="
curl -sS "https://${DI_HOST}/v1/tech-stack?url=https%3A%2F%2Fgithub.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${DI_HOST}" | python3 -m json.tool | head -n 40

echo
echo "== GET /v1/full-report =="
curl -sS "https://${DI_HOST}/v1/full-report?domain=cloudflare.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${DI_HOST}" | python3 -m json.tool | head -n 50

echo
echo "== GET /v1/audit =="
curl -sS "https://${SEO_HOST}/v1/audit?url=https%3A%2F%2Fwww.cloudflare.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${SEO_HOST}" | python3 -m json.tool | head -n 50

echo
echo "== GET /v1/sitemap =="
curl -sS "https://${SEO_HOST}/v1/sitemap?domain=cloudflare.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${SEO_HOST}" | python3 -m json.tool | head -n 40

echo
echo "== GET /v1/verify-email (zero-latency DNS/MX/SPF/DMARC risk score) =="
curl -sS "https://${CV_HOST}/v1/verify-email?email=hello%40apify.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${CV_HOST}" | python3 -m json.tool

echo
echo "== POST /v1/verify-emails (up to 50) =="
curl -sS -X POST "https://${CV_HOST}/v1/verify-emails" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${CV_HOST}" \
  -H "Content-Type: application/json" \
  -d '{"emails":["hello@apify.com","not-an-email"]}' | python3 -m json.tool
