import os
from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    ticker = data.get('ticker')
    message = data.get('message')

    token = os.environ.get('AAHPItwA0XX6N2kODJrvyegIkzkkC0Mph3k')
    chat_id = os.environ.get('8524780143')

    telegram_url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {'chat_id': chat_id, 'text': f"🚨 {ticker}: {message}"}

    requests.post(telegram_url, data=payload)
    return "OK", 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
  
