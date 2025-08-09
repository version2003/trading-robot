# 📁 FINAL AUTOMATED TRADING BOT WITH TELEGRAM CONTROL

# ✅ FILE: telegram_controller.py
import requests
from flask import Flask, request
import threading
import time
import MetaTrader5 as mt5
import pandas as pd
import pandas_ta as ta
from config import *

app = Flask(__name__)

bot_running = False

def fetch_data():
    rates = mt5.copy_rates_from_pos(SYMBOL, TIMEFRAME, 0, NUM_BARS)
    df = pd.DataFrame(rates)
    df['time'] = pd.to_datetime(df['time'], unit='s')
    df['ema9'] = ta.ema(df['close'], length=9)
    df['ema20'] = ta.ema(df['close'], length=20)
    df = df.dropna()
    return df

def generate_signal(df):
    if df['ema9'].iloc[-1] > df['ema20'].iloc[-1] and df['ema9'].iloc[-2] <= df['ema20'].iloc[-2]:
        return "buy"
    elif df['ema9'].iloc[-1] < df['ema20'].iloc[-1] and df['ema9'].iloc[-2] >= df['ema20'].iloc[-2]:
        return "sell"
    return None

def send_telegram(msg):
    url = f"https://api.telegram.org/bot7996830488:AAFvjnvd6TNW4VL7_IImI4c7KDh0agYP0aw/sendMessage"
    data = {"chat_id": 710420486, "text": msg}
    requests.post(url, data=data)

def place_order(signal):
    tick = mt5.symbol_info_tick(SYMBOL)
    price = tick.ask if signal == "buy" else tick.bid
    point = mt5.symbol_info(SYMBOL).point
    sl = price - SL_PIPS * point if signal == "buy" else price + SL_PIPS * point
    tp = price + TP_PIPS * point if signal == "buy" else price - TP_PIPS * point

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SYMBOL,
        "volume": LOT_SIZE,
        "type": mt5.ORDER_TYPE_BUY if signal == "buy" else mt5.ORDER_TYPE_SELL,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": 123456,
        "comment": "AUTO_EMA",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }
    return mt5.order_send(request)

def bot_loop():
    while True:
        if not bot_running:
            time.sleep(2)
            continue
        df = fetch_data()
        signal = generate_signal(df)
        if signal:
            send_telegram(f"📶 Signal: {signal.upper()} detected — Executing trade")
            result = place_order(signal)
            send_telegram(f"✅ Trade placed: {result.retcode}")
        else:
            send_telegram("📉 No valid signal detected")
        time.sleep(CHECK_INTERVAL)

@app.route(f"/bot7996830488:AAFvjnvd6TNW4VL7_IImI4c7KDh0agYP0aw", methods=["POST"])
def webhook():
    global bot_running
    data = request.get_json()
    msg = data['message']['text'].lower()
    if msg == "start":
        bot_running = True
        send_telegram("✅ Bot started")
    elif msg == "stop":
        bot_running = False
        send_telegram("🛑 Bot stopped")
    return "ok"

def start_bot():
    if not mt5.initialize():
        print("❌ MT5 init failed")
        return
    threading.Thread(target=bot_loop).start()
    app.run(port=5000)

if __name__ == "__main__":
    start_bot()

import csv
from datetime import datetime

def log_trade(signal, price, sl, tp):
    with open('trade_log.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), SYMBOL, signal, price, sl, tp])
        
    if result.retcode == mt5.TRADE_RETCODE_DONE:
        log_trade(signal, price, sl, tp)
