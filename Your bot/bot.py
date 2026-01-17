import telebot 
from telebot import types

API_TOKEN = "YOUR_TOKEN_FROM_BOTFATHER"
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "<b>Добро пожаловать! Это бот</b>", parse_mode="HTML")
    
# Create your commands, my advice: copy top and edit 'start' to 'yourcommand'

bot.infinity_polling()