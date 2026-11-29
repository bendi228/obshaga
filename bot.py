import logging
import telebot
from config import TOKEN
from agent import ask_agent
from logger import logger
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
@bot.message_handler(content_types=["text"])
def handle_text(message):
    case_id = message.message_id

    wait_msg = bot.send_message(
           message.chat.id, "⏳ Думаю над ответом..."
       )
    logger(case_id,'1_получено','-', '-' )

    category, action, answer = ask_agent(message.text)
    logger(case_id, '2_обработано_ИИ', category, action)

    if action == "передал человеку":
           answer = answer + "\n\n🔔 [Обращение передано оператору]"


    bot.send_message(message.chat.id, answer)
    logger(case_id, '3_отправленно_пользователю', category, action)

if __name__ == '__main__':
    bot.remove_webhook()
    bot.infinity_polling()
