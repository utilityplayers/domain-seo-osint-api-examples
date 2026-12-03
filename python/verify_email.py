#!/usr/bin/env python3
"""Zero-latency DNS/MX/SPF/DMARC + role/disposable risk scoring for one or more emails."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _rapidapi import docs_url, request  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify emails (single GET or bulk POST, max 50)")
    parser.add_argument("emails", nargs="+", help="Email address(es)")
    args = parser.parse_args()
    if len(args.emails) == 1:
        data = request("contactVerifier", "GET", "/v1/verify-email", query={"email": args.emails[0]})
    else:
        data = request("contactVerifier", "POST", "/v1/verify-emails", body={"emails": args.emails})
    print(json.dumps(data, indent=2, ensure_ascii=False))
    print("API docs:", docs_url("contactVerifier"), file=sys.stderr)


if __name__ == "__main__":
    main()
