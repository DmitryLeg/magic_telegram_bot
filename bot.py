import telebot
import requests

BOT_TOKEN = "7945226734:AAEd39nmfCHXP1JELhEkpu7vB29JEQqe0Y8"
API_URL = "https://Dmitryleg2.pythonanywhere.com/api/questions/public_ask/"

bot = telebot.TeleBot(BOT_TOKEN)

keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add("🔮 Задать вопрос")


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🔮 Привет! Я магический шар. Нажми кнопку и задай вопрос.",
        reply_markup=keyboard
    )


@bot.message_handler(func=lambda message: message.text == "🔮 Задать вопрос")
def ask_prompt(message):
    bot.send_message(message.chat.id, "Напиши свой вопрос...")


@bot.message_handler(func=lambda message: True)
def handle_question(message):
    try:
        response = requests.post(
            API_URL,
            json={"text": message.text}
        )

        if response.status_code == 200:
            answer = response.json()['answer']
            bot.reply_to(message, f"🔮 {answer}")
        else:
            bot.reply_to(message, "❌ Ошибка, попробуй позже")
    except:
        bot.reply_to(message, "❌ Не могу подключиться к API")


print("🤖 Бот запущен...")
bot.polling()