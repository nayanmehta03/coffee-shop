import hashlib
import hmac
import requests
import logging
from config import JIOPAY

logger = logging.getLogger(__name__)

def initiate_sale(order_id, amount):
    payload = {
        # "aggregatorID": "JP2000000000001",
        "merchantId": JIOPAY["MERCHANT_ID"],
        "merchantTxnNo": order_id,
        "amount": f"{amount:.2f}",
        "currencyCode": "356",
        "payType": "0",
        "customerEmailID": "customer@test.com",
        "transactionType": "SALE",
        "returnURL": JIOPAY["RETURN_URL"],
        "txnDate": JIOPAY["txn_date"](),
    }

    payload["secureHash"] = generate_jiopay_secure_hash(
    payload,
    JIOPAY["SECRET"])

    logger.info(f"JioPay initiateSale payload: {payload}")

    response = requests.post(
        JIOPAY["INITIATE_URL"],
        json=payload,
        timeout=10
    )

    logger.info(f"JioPay HTTP status: {response.status_code}")
    logger.info(f"JioPay raw response: {response.text}")

    return response.json()


def generate_jiopay_secure_hash(payload: dict, secret_key: str) -> str:
    """
    Generate JioPay secureHash as per official documentation:
    - Sort keys alphabetically
    - Concatenate VALUES only (no delimiter)
    - HMAC-SHA256 using SECRET_KEY
    - Lowercase hex output
    """

    # 1️⃣ Remove secureHash if present (very important)
    data = {k: str(v) for k, v in payload.items() if k != "secureHash"}

    # 2️⃣ Sort keys alphabetically
    sorted_keys = sorted(data.keys())

    # 3️⃣ Concatenate values only
    message_string = "".join(data[key] for key in sorted_keys)

    logger.info(f"JioPay hash message string: {message_string}")

    # 4️⃣ Generate HMAC-SHA256
    hmac_hash = hmac.new(
        key=secret_key.encode("utf-8"),
        msg=message_string.encode("utf-8"),
        digestmod=hashlib.sha256
    ).hexdigest()

    logger.info(f"JioPay secureHash generated: {hmac_hash}")

    return hmac_hash

