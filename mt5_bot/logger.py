import csv
from datetime import datetime

def log_trade(signal, price, result):
    with open('trade_log.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), signal, price, result])
