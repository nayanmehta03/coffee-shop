
from flask import Flask, render_template, request, jsonify, redirect
import uuid
from models import CATALOGUE
from jiopay import initiate_sale
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

app = Flask(__name__)
ORDERS = {}

@app.route("/")
def home():
    return render_template("index.html", catalogue=CATALOGUE)

@app.route("/create-order", methods=["POST"])
def create_order():
    try:
        logger.info("Create order request received")

        data = request.get_json()
        cart = data.get("cart", [])

        if not cart:
            logger.warning("Empty cart received")
            return jsonify({"error": "Cart is empty"}), 400

        amount = 0.0
        for item in cart:
            price = float(item.get("price", 0))
            qty = int(item.get("qty", 0))
            amount += price * qty

        logger.info(f"Calculated order amount: {amount}")

        order_id = str(uuid.uuid4())
        ORDERS[order_id] = {
            "cart": cart,
            "amount": amount,
            "status": "CREATED"
        }

        resp = initiate_sale(order_id, amount)
        logger.info(f"JioPay response: {resp}")

        if resp.get("responseCode") != "R1000":
            logger.error(f"JioPay error: {resp}")
            return jsonify({"error": "Payment initiation failed"}), 500

        if resp.get("responseCode") == "R1000":
            redirect_url = f"{resp['redirectURI']}?tranCtx={resp['tranCtx']}"
            return jsonify({"redirectUrl": redirect_url})

    except Exception:
        logger.exception("Unhandled exception during order creation")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/payment/callback", methods=["POST"])
def payment_callback():
    data = request.form.to_dict()
    logger.info(f"JioPay callback: {data}")

    order_id = data.get("merchantTxnNo")
    if data.get("responseCode") == "0000":
        ORDERS[order_id]["status"] = "PAID"
        return redirect("/success")
    return redirect("/failure")

@app.route("/success")
def success():
    return render_template("success.html")

@app.route("/failure")
def failure():
    return render_template("failure.html")

if __name__ == "__main__":
    app.run(debug=True)
