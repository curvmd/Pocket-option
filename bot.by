import os
import time
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests

print("PORNIRE BOT...")

TWELVE_DATA_KEY = os.environ.get("TWELVE_DATA_KEY")
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

SYMBOL = "EUR/USD"
INTERVAL = "1min"

class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Botul ruleaza!")

def start_web_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    print(f"Server web pornit pe portul {port}")
    server.serve_forever()

def send_telegram(message):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("Lipsesc datele Telegram!")
        return
    tg_host = "api." + "telegram.org"
    url = f"https://{tg_host}/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "Markdown"}
    requests.post(url, json=payload)

def get_market_data():
    td_host = "api." + "twelvedata.com"
    rsi_url = f"https://{td_host}/rsi?symbol={SYMBOL}&interval={INTERVAL}&time_period=14&apikey={TWELVE_DATA_KEY}"
    price_url = f"https://{td_host}/price?symbol={SYMBOL}&apikey={TWELVE_DATA_KEY}"
    
    rsi_res = requests.get(rsi_url).json()
    price_res = requests.get(price_url).json()
    
    if "values" in rsi_res and "price" in price_res:
        rsi = float(rsi_res["values"][0]["rsi"])
        price = float(price_res["price"])
        return price, rsi
    return None, None

def run_bot():
    send_telegram("🤖 Botul de analiză a pornit cu succes pe Render!")
    while True:
        try:
            price, rsi = get_market_data()
            if price and rsi:
                if rsi < 30:
                    send_telegram(f"🟢 *Semnal Potențial BUY (CALL)*\nPereche: {SYMBOL}\nPreț: {price}\nRSI: {rsi:.2f}")
                elif rsi > 70:
                    send_telegram(f"🔴 *Semnal Potențial SELL (PUT)*\nPereche: {SYMBOL}\nPreț: {price}\nRSI: {rsi:.2f}")
        except Exception as e:
            print(f"Eroare: {e}")
        
        time.sleep(60)

if __name__ == "__main__":
    threading.Thread(target=start_web_server, daemon=True).start()
    run_bot()
