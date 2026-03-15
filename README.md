# Payment MCP Server

MCP server for `payment-services` Spring Boot backend (port 7072).

## Prerequisites
- Python 3.11+
- `payment-services` running on `http://localhost:7072`
- MongoDB on `localhost:27017`

## Setup

```bash
cd payment-mcp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python server.py
```

## Environment Variables
| Variable | Default | Description |
|---|---|---|
| `PAYMENT_BASE_URL` | `http://localhost:7072` | Base URL of payment-services |

## Available Tools
| Tool | Description |
|---|---|
| `submit_payment` | Submit a payment (CR/AC/ZD/BTA) for an order |
| `void_payment` | Void/reverse a payment when an order is cancelled |

## Payment Types
| Code | Meaning | Card Details Required |
|---|---|---|
| `CR` | Credit card | ✅ Yes |
| `AC` | Account | ❌ No |
| `ZD` | Digital wallet | ❌ No |
| `BTA` | Business Travel Account | ❌ No |
