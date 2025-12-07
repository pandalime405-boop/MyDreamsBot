from flask import Flask
from threading import Thread

# Створюємо Flask додаток
app = Flask('')

# Головна сторінка, яка відповідає на запит
@app.route('/')
def home():
    return "Bot is alive! 🚀"

# Функція запуску сервера в окремому потоці
def run():
    app.run(host='0.0.0.0', port=8080)

# Функція, яку викликаєш в main.py
def keep_alive():
    t = Thread(target=run)
    t.start()
