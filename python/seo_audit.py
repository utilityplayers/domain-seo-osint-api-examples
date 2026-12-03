#!/usr/bin/env python3
"""On-page SEO audit, sitemap discovery, or heading/link outline."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _rapidapi import docs_url, request  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Website SEO audit / sitemap / headings-links")
    parser.add_argument("target", help="Page URL (audit, headings-links) or domain (sitemap)")
    parser.add_argument("--mode", choices=["audit", "sitemap", "headings-links"], default="audit")
    args = parser.parse_args()
    if args.mode == "sitemap":
        domain = args.target
        if domain.startswith("http"):
            domain = urlparse(domain).hostname or domain
        data = request("seoAudit", "GET", "/v1/sitemap", query={"domain": domain})
    elif args.mode == "headings-links":
        url = args.target if args.target.startswith("http") else f"https://{args.target}"
        data = request("seoAudit", "GET", "/v1/headings-links", query={"url": url})
    else:
        url = args.target if args.target.startswith("http") else f"https://{args.target}"
        data = request("seoAudit", "GET", "/v1/audit", query={"url": url})
    print(json.dumps(data, indent=2, ensure_ascii=False))
    print("API docs:", docs_url("seoAudit"), file=sys.stderr)


if __name__ == "__main__":
    main()
