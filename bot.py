import os
import time
import threading
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler

print("PORNIRE BOT...", flush=True)

KEY = os.environ.get("TWELVE_DATA_KEY", "").strip()
TOKEN = os.environ.get("TELEGRAM_TOKEN", "").strip()
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

def web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), H).serve_forever()

def tg(msg):
    host = "https://api." + "telegram.org"
    url = f"{host}/bot{TOKEN}/sendMessage"
    r = requests.post(url, json={"chat_id": CHAT_ID, "text": msg})
    print("TG:", r.text, flush=True)

def bot():
    tg("Botul a pornit pe Render!")
    td = "https://api." + "twelvedata.com"
    while True:
        try:
            rsi_r = requests.get(f"{td}/rsi?symbol=EUR/USD&interval=1min&time_period=14&apikey={KEY}").json()
            pr_r = requests.get(f"{td}/price?symbol=EUR/USD&apikey={KEY}").json()
            if "values" in rsi_r and "price" in pr_r:
                rsi = float(rsi_r["values"][0]["rsi"])
                pr = float(pr_r["price"])
                if rsi < 30:
                    tg(f"BUY EUR/USD | Pret: {pr} | RSI: {rsi:.2f}")
                elif rsi > 70:
                    tg(f"SELL EUR/USD | Pret: {pr} | RSI: {rsi:.2f}")
        except Exception as e:
            print("Err:", e, flush=True)
        time.sleep(60)

if __name__ == "__main__":
    threading.Thread(target=web, daemon=True).start()
    bot()
