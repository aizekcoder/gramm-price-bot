import os
import logging
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
COIN_ID = "the-open-network"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("gram_price_bot")

COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"
TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"


def get_price():
    params = {"ids": COIN_ID, "vs_currencies": "rub,usd"}
    resp = requests.get(COINGECKO_URL, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    return data[COIN_ID]["rub"], data[COIN_ID]["usd"]


def format_message(rub, usd):
    return f"{rub:,.2f}₽ ({usd:,.2f}$)".replace(",", " ")


def send_to_telegram(text):
    resp = requests.post(TELEGRAM_URL, data={"chat_id": CHAT_ID, "text": text, "disable_notification": True}, timeout=15)
    resp.raise_for_status()


if __name__ == "__main__":
    rub, usd = get_price()
    message = format_message(rub, usd)
    send_to_telegram(message)
    log.info("Опубликовано: %s", message)
