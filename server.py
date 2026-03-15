import os
import json
import httpx
from mcp.server.fastmcp import FastMCP

# Configuration
BASE_URL = os.environ.get("PAYMENT_BASE_URL", "http://localhost:7072")
API_PREFIX = f"{BASE_URL}/payment-services"

# Initialize MCP Server
mcp = FastMCP(
    "Payment Service",
    instructions="MCP server for payment operations — submit payments and void/refund payments for orders.",
)


@mcp.tool()
async def submit_payment(
    cart_id: str,
    payment_type: str,
    payment_amount: float,
    card_number: str = None,
    expiry_date: str = None,
    cvv: str = None,
) -> str:
    """Submit a payment for an order directly via the payment service.

    Args:
        cart_id: The cart ID linked to the order
        payment_type: Payment method — one of:
            "CR" (Credit card — requires card details),
            "AC" (Account),
            "ZD" (Digital wallet),
            "BTA" (Business Travel Account)
        payment_amount: Amount to pay, e.g. 199.99
        card_number: Card number (CR only), e.g. "4111111111111111"
        expiry_date: Card expiry date (CR only), e.g. "12/26"
        cvv: Card CVV (CR only), e.g. "123"

    Returns:
        PaymentResponse with cartId, balanceAmount, fulfillment status, and any error details.
    """
    payload = {
        "cartId": cart_id,
        "paymentType": payment_type.upper(),
        "paymentAmount": payment_amount,
    }
    if payment_type.upper() == "CR" and card_number:
        payload["cardDetails"] = {
            "cardNumber": card_number,
            "expiryDate": expiry_date,
            "CVV": cvv,
        }
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_PREFIX}/submit-payment",
            json=payload,
            timeout=30.0,
        )
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)


@mcp.tool()
async def void_payment(order_id: str) -> str:
    """Void (refund/reverse) a payment for an order.

    Used when an order is cancelled to reverse the payment transaction.

    Args:
        order_id: The order ID whose payment should be voided, e.g. "64abc123def456"
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{API_PREFIX}/void-payment/{order_id}",
            timeout=30.0,
        )
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)


if __name__ == "__main__":
    mcp.run()
