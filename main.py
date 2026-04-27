import telebot
import subprocess
import os

# Вставь сюда токен от @BotFather
TOKEN = '8709922349:AAHSRyYkoNMbggobEpYCHZ2IyQ81EBKvDYs'
bot = telebot.TeleBot(TOKEN)

# ID твоего аккаунта, чтобы чужие не управляли впн
ADMIN_ID = 123456789 

@bot.message_handler(commands=['start'])
def start(message):
    if message.from_user.id == ADMIN_ID:
        markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Статус 📊", "Перезапуск 🔄")
        bot.send_message(message.chat.id, "--- Nexus VPN Control ---", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "Статус 📊")
def status(message):
    if message.from_user.id == ADMIN_ID:
        # Проверяем, запущен ли процесс xray
        p = subprocess.run(['pgrep', 'xray'], capture_output=True, text=True)
        if p.stdout:
            bot.send_message(message.chat.id, "✅ VPN запущен и работает.")
        else:
            bot.send_message(message.chat.id, "❌ VPN остановлен.")

@bot.message_handler(func=lambda message: message.text == "Перезапуск 🔄")
def restart(message):
    if message.from_user.id == ADMIN_ID:
        bot.send_message(message.chat.id, "🔄 Перезапускаю Xray...")
        os.system("pkill xray")
        # Тут должна быть команда запуска твоего xray с конфигом
        subprocess.Popen(["./xray", "-c", "config.json"])
        bot.send_message(message.chat.id, "✅ Готово.")

bot.polling(none_stop=True)