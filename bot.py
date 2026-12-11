import logging
import telebot
import csv
from config import TOKEN
from agent import ask_agent
from logger import logger
from report import reporter
import hashlib

telebot.logger.setLevel(logging.DEBUG)

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def welcome(message):
    bot.send_message(
        message.chat.id, 'Привет! Добро пожаловать в лучшего бота нашего общежития, я постараюсь ответить на все твои вопросы!'
    )
@bot.message_handler(commands=['report'])
def report(message):
    stat = reporter()
    bot.send_message(message.chat.id,
                     f'статистика: \n 'f'передано человеку: {stat[0]}  \n ответил сам: {stat[1]}  \n отказал в ответе: {stat[2]}  \n жалоб подано: {stat[3]} \n задано вопросов: {stat[4]} \n заявок создано: {stat[5]} \n написали не по теме: {stat[6]} \n ошибки: {stat[7]}'
    )
@bot.message_handler(commands=['verification'])
def verifivation(message):
    c = 0
    with open("log.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")
        next(reader)
        l = list(reader)
        for line in range(len(l) - 1):
            my_line = (str(l[line][0]) + str(l[line][1]) + str(l[line][2])+str(l[line][3])+str(l[line][4])+str(l[line][5])+str(l[line][6]))
            my_hash = hashlib.sha256(my_line.encode()).hexdigest()
            hash_drun = l[line+1][6]
            if my_hash != hash_drun:
                bot.send_message(message.chat.id, f'Хэш цепочка повреждена в {line + 1} строке ')
                c +=1
        if c == 0:
            bot.send_message(message.chat.id,'Хэш цепочка целостна')
        else:
            bot.send_message(message.chat.id, f'Хэш цепочка повреждена {c} раз')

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
    try:
        bot.delete_message(message.chat.id, wait_msg.message_id)
    except:
        pass

@bot.message_handler(
    content_types=[
        'photo',
        'sticker',
        'voice',
        'video',
        'document',
        'audio',
        'location',
        'contact',])
def handle_non_text(message):
    bot.reply_to(
        message,
        '⚠️ Извините, я принимаю только текстовые сообщения.\nПожалуйста, опишите вашу проблему или вопрос текстом.',)

if __name__ == '__main__':
    bot.remove_webhook()
    bot.infinity_polling()
