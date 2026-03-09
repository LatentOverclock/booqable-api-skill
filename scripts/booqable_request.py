#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request


def fail(msg: str, code: int = 1):
    print(msg, file=sys.stderr)
    sys.exit(code)


def build_url(slug: str, path: str, query: str | None):
    normalized = path.lstrip('/')
    base = f"https://{slug}.booqable.com/api/4/"
    url = urllib.parse.urljoin(base, normalized)
    if query:
      sep = '&' if '?' in url else '?'
      url = f"{url}{sep}{query}"
    return url


def main():
    parser = argparse.ArgumentParser(description="Call Booqable API v4")
    parser.add_argument("--method", required=True, choices=["GET", "POST", "PATCH", "DELETE"])
    parser.add_argument("--path", required=True, help="API path, e.g. customers or orders/<id>")
    parser.add_argument("--query", help="Raw query string, e.g. page[size]=10&include=customer")
    parser.add_argument("--body", help="Inline JSON string body")
    parser.add_argument("--body-file", help="Path to JSON payload file")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument(
        "--user-agent",
        default="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    )
    args = parser.parse_args()

    slug = os.getenv("BOOQABLE_COMPANY_SLUG")
    token = os.getenv("BOOQABLE_ACCESS_TOKEN")

    if not slug:
        fail("Missing BOOQABLE_COMPANY_SLUG")
    if not token:
        fail("Missing BOOQABLE_ACCESS_TOKEN")

    body_bytes = None
    if args.body and args.body_file:
        fail("Use either --body or --body-file, not both")

    if args.body_file:
        with open(args.body_file, "rb") as f:
            body_bytes = f.read()
    elif args.body:
        body_bytes = args.body.encode("utf-8")

    if body_bytes:
        try:
            json.loads(body_bytes.decode("utf-8"))
        except Exception as exc:
            fail(f"Body is not valid JSON: {exc}")

    url = build_url(slug, args.path, args.query)

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "User-Agent": args.user_agent,
    }
    if body_bytes is not None:
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url=url, method=args.method, data=body_bytes, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            print(f"HTTP {resp.status}")
            try:
                print(json.dumps(json.loads(raw), indent=2, ensure_ascii=False))
            except Exception:
                print(raw)
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", errors="replace") if err.fp else ""
        print(f"HTTP {err.code}", file=sys.stderr)
        if raw:
            try:
                print(json.dumps(json.loads(raw), indent=2, ensure_ascii=False), file=sys.stderr)
            except Exception:
                print(raw, file=sys.stderr)
        sys.exit(2)
    except Exception as exc:
        fail(f"Request failed: {exc}", 3)


if __name__ == "__main__":
    main()
