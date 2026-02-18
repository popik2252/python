#8515767350:AAGJdrGYlkqLVKqSSRgC7ZynGys2kNj4xwI
import telebot 
from datetime import date
today = date.today()
bot = telebot.TeleBot("8515767350:AAGJdrGYlkqLVKqSSRgC7ZynGys2kNj4xwI")

@bot.message_handler(commands=["start"])
def main(chat):
    bot.send_message(chat.chat.id, f"привет {chat.from_user.first_name}")
    if today.isoweekday() == 1:
        bot.send_message(chat.chat.id, """понедельник
1 классный час
2 биология
3 физ-ра
4 русский
5 алгебра
6 история""")
    elif today.isoweekday() == 2:
        bot.send_message(chat.chat.id, """вторник
1 англиский
2 география
3 химия
4 литература
5 биология
6 геометрия""")
    elif today.isoweekday() == 3:
        bot.send_message(chat.chat.id, """среда
1 родной
2 химия
3 родной
4 история
5 русский
6 алгебра""")
    elif today.isoweekday() == 4:
        bot.send_message(chat.chat.id, """четверг
1 класный час
2 общество
3 англиский язык
4 литература
5 физика
6 алгебра""")
    elif today.isoweekday() == 5:
        bot.send_message(chat.chat.id,"""пятница
1 физика
2 родной
3 химия
4 музыка
5 физра
6 русский
7 геометрия""")
    elif today.isoweekday() == 6:
        bot.send_message(chat.chat.id,"""суббота
1 обзр
2 труд
3 ведение в химию
4 география
5 информатика
6 вероятность""")
    elif today.isoweekday() == 7:
        bot.send_message(chat.chat.id,"воскресенье. ебанутый? в воскресенье нет уроков!!")


bot.polling(non_stop=True)