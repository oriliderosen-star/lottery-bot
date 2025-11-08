# main.py для Heroku
import os
import time
import requests
import schedule
from datetime import datetime

print("🎰 Лотерейный бот запущен!")

# Настройки из переменных окружения (безопасно!)
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_TOKEN', '7974822011:AAHVUVK6Dy5oYbr5cE-qSwE-qlUPOV7zMCw')
TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', '-1003290264484')

class HerokuLotteryBot:
    def __init__(self):
        self.token = TELEGRAM_BOT_TOKEN
        self.chat_id = TELEGRAM_CHAT_ID
        
    def send_telegram(self, message):
        """Отправка сообщения в Telegram"""
        url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        data = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": "HTML"
        }
        try:
            response = requests.post(url, json=data, timeout=10)
            print(f"✅ Сообщение отправлено: {message[:50]}...")
            return True
        except Exception as e:
            print(f"❌ Ошибка отправки: {e}")
            return False

    def check_lottery(self):
        """Проверка лотереи (упрощенная версия)"""
        try:
            self.send_telegram("🔍 Проверяю лотерею в 9:00...")
            
            # Здесь будет парсинг, пока просто тест
            current_time = datetime.now().strftime("%d.%m.%Y %H:%M")
            message = f"""
🎰 <b>Проверка лотереи Дважды Два</b>

⏰ Время: {current_time}
📊 Статус: Бот работает на Heroku!
🔜 Скоро будет парсинг реальных данных

<b>Режим работы:</b>
• 9:00 - утренний отчет
• Каждые 30 минут - проверка
            """.strip()
            
            self.send_telegram(message)
            return True
            
        except Exception as e:
            self.send_telegram(f"❌ Ошибка проверки: {str(e)}")
            return False

    def morning_report(self):
        """Утренний отчет в 9:00"""
        self.send_telegram("🌅 <b>Доброе утро! Запускаю сбор ночных тиражей...</b>")
        self.check_lottery()

    def setup_schedule(self):
        """Настройка расписания"""
        # Утренний отчет
        schedule.every().day.at("09:00").do(self.morning_report)
        
        # Проверка каждые 30 минут
        schedule.every(30).minutes.do(self.check_lottery)
        
        print("📅 Расписание настроено!")

    def run(self):
        """Запуск бота"""
        self.send_telegram("🤖 <b>Лотерейный бот запущен на Heroku!</b>")
        self.setup_schedule()
        
        # Бесконечный цикл
        while True:
            try:
                schedule.run_pending()
                time.sleep(60)  # Проверяем каждую минуту
            except Exception as e:
                print(f"❌ Ошибка в главном цикле: {e}")
                time.sleep(60)

# Запуск бота
if __name__ == "__main__":
    bot = HerokuLotteryBot()
    bot.run()