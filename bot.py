import logging
import telebot
from config import TOKEN

telebot.logger.setLevel(logging.DEBUG)

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def welcome(message):
    bot.send_message(
        message.chat.id, 'Привет! Добро пожаловать в лучшего бота нашего общежития, я постараюсь ответить на все твои вопросы!!'
    )
@bot.message_handler(commands=['report'])
def report(message):
    bot.send_message(
        message.chat.id,''
    )

if __name__ == '__main__':
    bot.remove_webhook()
    bot.infinity_polling()
