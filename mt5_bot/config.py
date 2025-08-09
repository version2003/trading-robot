import MetaTrader5 as mt5

SYMBOL = "XAUUSDm"
LOT_SIZE = 0.1
SL_PIPS = 200  # 20 pips for scalping
TP_PIPS = 1200  # around 120 pips (between 100–150)
TIMEFRAME = mt5.TIMEFRAME_M15
NUM_BARS = 100

# Telegram Bot config

TELEGRAM_BOT_TOKEN = "7996830488:AAFvjnvd6TNW4VL7_IImI4c7KDh0agYP0aw"
TELEGRAM_CHAT_ID = "710420486"

CHECK_INTERVAL = 60  # check every 60 seconds