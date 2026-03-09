# Booqable API v4 quick reference

## Endpoint

- Base: `https://{company_slug}.booqable.com/api/4/`

Examples:
- `GET /api/4/customers`
- `GET /api/4/orders?include=customer`

## Authentication

Use Bearer token:

- Header: `Authorization: Bearer <access_token>`

Example:

```bash
curl --request GET \
  --url 'https://example.booqable.com/api/4/customers' \
  --header 'Authorization: Bearer <ACCESS_TOKEN>'
```

## Response formats

- Default: JSON:API style
- Nested JSON style: append `.json` to resource path

Examples:
- `GET /api/4/orders?include=customer`
- `GET /api/4/orders.json?include=customer`

## Query patterns

- Pagination: `page[number]=1&page[size]=25`
- Include relations: `include=customer`
- Select fields: `fields[orders]=starts_at,stops_at`
- Filtering: `filter[...]` keys per resource docs

## Common resources

- `customers`
- `products`
- `product-groups`
- `orders`
- `plannings`
- `stock-items`
- `payments`
- `documents`

## Useful practice

1. Start with list endpoint + small `page[size]`.
2. Capture IDs from response.
3. Use item endpoint for detail read.
4. Perform write with explicit JSON payload file.
