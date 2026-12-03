#!/usr/bin/env python3
"""Domain OSINT: RDAP/WHOIS, DNS, tech stack, or the combined full report."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _rapidapi import docs_url, request  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Domain WHOIS RDAP / DNS / tech stack / full report")
    parser.add_argument("domain", help="Domain (for rdap/dns/full-report) or URL (for tech-stack)")
    parser.add_argument(
        "--mode",
        choices=["full-report", "rdap", "dns", "tech-stack"],
        default="full-report",
    )
    args = parser.parse_args()
    if args.mode == "rdap":
        data = request("domainIntel", "GET", "/v1/rdap", query={"domain": args.domain})
    elif args.mode == "dns":
        data = request("domainIntel", "GET", "/v1/dns", query={"domain": args.domain})
    elif args.mode == "tech-stack":
        url = args.domain if args.domain.startswith("http") else f"https://{args.domain}"
        data = request("domainIntel", "GET", "/v1/tech-stack", query={"url": url})
    else:
        data = request("domainIntel", "GET", "/v1/full-report", query={"domain": args.domain})
    print(json.dumps(data, indent=2, ensure_ascii=False))
    print("API docs:", docs_url("domainIntel"), file=sys.stderr)


if __name__ == "__main__":
    main()
