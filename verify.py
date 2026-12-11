import telebot
import csv
from config import TOKEN

import hashlib
bot = telebot.TeleBot(TOKEN)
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
