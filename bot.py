import logging
import telebot
from config import TOKEN
from agent import ask_agent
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
       # 1. Отправляем сообщение, чтобы пользователь видел, что бот не завис
       wait_msg = bot.send_message(
           message.chat.id, "⏳ Думаю над ответом..."
       )

       # 2. Передаём текст из Телеграма в твою функцию из agent.py
       category, action, answer = ask_agent(message.text)

       # 3. Если ИИ решил позвать человека, добавим плашку в конец ответа
       if action == "передал человеку":
           answer = answer + "\n\n🔔 [Обращение передано оператору]"

       # 4. Отправляем готовый ответ в Телеграм
       bot.send_message(message.chat.id, answer)
if __name__ == '__main__':
    bot.remove_webhook()
    bot.infinity_polling()
