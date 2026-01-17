import telebot 
from telebot import types

API_TOKEN = "YOUR_TOKEN_FROM_BOTFATHER"
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "<b>Welcome this is bot!</b>", parse_mode="HTML")
    
# Create your commands, my advice: copy top and edit 'start' to 'yourcommand'

"""
Example

@bot.message_handler(commands=['help'])
def start(message):
    bot.send_message(message.chat.id, "<b>Help information</b>", parse_mode="HTML")

"""

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "<b>Добро пожаловать! Это бот</b>", parse_mode="HTML")

bot.infinity_polling()