---
name: booqable-api
description: Access and operate the Booqable API v4 for rental business workflows. Use when a user asks to read or update Booqable data (customers, products, orders, stock, invoices, payments, etc.), synchronize Booqable records, or automate Booqable API calls.
---

Use this skill to make safe, repeatable calls to Booqable API v4.

## Configure credentials

Set these environment variables before API calls:

- `BOOQABLE_COMPANY_SLUG` (example: `my-company`)
- `BOOQABLE_ACCESS_TOKEN` (Booqable API access token)

Base URL format:

- `https://{company_slug}.booqable.com/api/4/`

Auth header:

- `Authorization: Bearer <token>`

## Fast path

Use the bundled script for all requests:

```bash
python3 skills/booqable-api/scripts/booqable_request.py \
  --method GET \
  --path customers \
  --query 'page[size]=10'
```

Common examples:

```bash
# List latest customers (JSON API format)
python3 skills/booqable-api/scripts/booqable_request.py --method GET --path customers --query 'page[size]=25'

# Nested JSON response
python3 skills/booqable-api/scripts/booqable_request.py --method GET --path customers.json --query 'page[size]=25'

# Fetch one order
python3 skills/booqable-api/scripts/booqable_request.py --method GET --path orders/<ORDER_ID>

# Create customer (JSON API payload)
python3 skills/booqable-api/scripts/booqable_request.py \
  --method POST \
  --path customers \
  --body-file ./payloads/create-customer.json

# Update customer
python3 skills/booqable-api/scripts/booqable_request.py \
  --method PATCH \
  --path customers/<CUSTOMER_ID> \
  --body-file ./payloads/update-customer.json
```

## Guardrails

- Prefer `GET` first to verify IDs and current state before writes.
- For write operations (`POST/PATCH/DELETE`), summarize intended change before executing.
- Keep payloads in files (`--body-file`) for auditability.
- If API returns 401/403, stop and ask user to refresh token/permissions.
- If API returns 429, back off and retry after the provided delay.

## Reference

For details on endpoint patterns, response formats (`jsonapi` vs `.json`), and examples, read:

- `references/booqable-v4-quick-reference.md`
