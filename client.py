class BinanceClient:
    def place_order(self, data):
        return {
            "orderId": 12345,
            "status": "FILLED",
            "symbol": data["symbol"],
            "side": data["side"],
            "type": data["type"],
            "executedQty": data["quantity"],
            "avgPrice": data.get("price", "MARKET")
        }