
from datetime import datetime

JIOPAY = {
    "MERCHANT_ID": "JPSL00000000007",
    "SECRET": "abc",
    "INITIATE_URL": "https://uat.jiopay.co.in/tsp/pg/api/v2/initiateSale",
    "RETURN_URL": "https://coffee-shop-666703236634.asia-south1.run.app/payment/callback",
    "txn_date": lambda: datetime.now().strftime("%Y%m%d%H%M%S")
}

#https://coffee-shop-666703236634.asia-south1.run.app

PROD_JIOPAY = {
    "MERCHANT_ID": "JP2000000000016",
    "SECRET": "bc400a4b14e04f1b85b63afc8f4d10b6",
    "INITIATE_URL": "https://jiopay.co.in/pg/api/v2/initiateSale",
    "RETURN_URL": "http://127.0.0.1:5000/payment/callback",
    "txn_date": lambda: datetime.now().strftime("%Y%m%d%H%M%S")
}