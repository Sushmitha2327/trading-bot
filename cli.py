from client import BinanceClient
from logger import log

log("Trading bot started 🚀")

client = BinanceClient()

symbol = input("Enter symbol (e.g. BTCUSDT): ").upper()
side = input("Enter side (BUY/SELL): ").upper()
order_type = input("Enter type (MARKET/LIMIT): ").upper()
quantity = float(input("Enter quantity: "))

price = None

if order_type == "LIMIT":
    price = float(input("Enter price: "))

    if price <= 0:
        print("Price must be greater than 0.")
        exit()

if side not in ["BUY", "SELL"]:
    print("Invalid side! Enter BUY or SELL.")
    exit()

if order_type not in ["MARKET", "LIMIT"]:
    print("Invalid order type! Enter MARKET or LIMIT.")
    exit()

if quantity <= 0:
    print("Quantity must be greater than 0.")
    exit()

data = {
    "symbol": symbol,
    "side": side,
    "type": order_type,
    "quantity": quantity
}

if price is not None:
    data["price"] = price

try:
    log("Placing order...")
    response = client.place_order(data)
    log(f"Response: {response}")
except Exception as e:
    log(f"Error: {e}")