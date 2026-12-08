import os
import telebot
from dotenv import load_dotenv

load_dotenv()  # читає .env і додає змінні в оточення
bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Привіт! Напиши щось, і я повторю.")


@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, message.text)


if __name__ == "__main__":  # точка входу
    bot.infinity_polling()
