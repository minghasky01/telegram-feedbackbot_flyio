import os
import threading
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running on Fly.io!"

def run_flask():
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 8080)))

if __name__ == '__main__':
    threading.Thread(target=run_flask).start()
    print("🤖 Telegram bot would start here (placeholder for run_polling)")
