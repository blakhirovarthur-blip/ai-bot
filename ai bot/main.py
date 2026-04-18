import telebot
from logic import get_class

# Замени 'TOKEN' на токен твоего бота
bot = telebot.TeleBot("8772739863:AAG6_b-WjuwIdboCYB-g0Mcz0ZYYEGRHHWU")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши команду /hello, /bye, /pass, /emodji или /coin  ")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "пока.")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "привет!")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)

    model_path = "model/keras.h5"
    labels_path = 'model/labels.txt' 
    result = get_class(file_name, model_path, labels_path)
    bot.reply_to(message, f"{result}")


# Запускаем бота
bot.polling()
