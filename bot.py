import telebot

TOKEN = "8890021410:AAHsU3us6qrSdZYeM9aM1jYx9kYzmX6Alb8"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    user_name = message.from_user.first_name
    bot.reply_to(message, f"أهلاً بك يا {user_name}! هذا البوت يعمل الآن من السيرفر السحابي للأبد! 🚀")

@bot.message_handler(func=lambda message: True)
def echo(message):
    text = message.text
    if "مرحبا" in text or "السلام" in text:
        bot.reply_to(message, "وعليكم السلام ورحمة الله وبركاته!")
    elif "من انت" in text:
        bot.reply_to(message, "أنا بوت ذكي شغال على السيرفر بدون انقطاع.")
    else:
        bot.reply_to(message, f"استلمت رسالتك: {text}")

bot.infinity_polling()
