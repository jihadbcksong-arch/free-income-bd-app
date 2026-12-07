import os
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
ADMIN_ID = 8712707816

if not TOKEN:
    raise RuntimeError('TELEGRAM_BOT_TOKEN secret is missing')

bot = telebot.TeleBot(TOKEN)

users = {}
tasks = []


def get_user(user_id):
    if user_id not in users:
        users[user_id] = {'balance': 0, 'referrals': 0, 'history': [], 'pending': False}
    return users[user_id]


def main_menu():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row('📺 Watch Ads', '📋 Daily Tasks')
    kb.row('👥 Refer & Earn', '💰 My Balance')
    kb.row('💳 Withdraw', '📜 Transaction History')
    return kb


@bot.message_handler(commands=['start'])
def start(message):
    user = get_user(message.from_user.id)
    bot.send_message(message.chat.id, '🏠 Welcome to FREE INCOME BD!\n\nআপনার অ্যাকাউন্ট তৈরি হয়েছে।', reply_markup=main_menu())


@bot.message_handler(commands=['admin'])
def admin(message):
    if message.from_user.id != ADMIN_ID:
        return bot.reply_to(message, '⛔ Admin access denied.')
    bot.send_message(message.chat.id, '🔐 FREE INCOME BD ADMIN PANEL\n\n📋 Tasks: /task_review\n💳 Withdrawals: /withdraw_review\n👥 Users: /users')


@bot.message_handler(commands=['users'])
def total_users(message):
    if message.from_user.id == ADMIN_ID:
        bot.send_message(message.chat.id, f'👥 Total users: {len(users)}')


@bot.message_handler(commands=['addtask'])
def add_task(message):
    if message.from_user.id != ADMIN_ID:
        return
    task = message.text.partition(' ')[2].strip()
    if not task:
        return bot.reply_to(message, 'ব্যবহার: /addtask Task description')
    tasks.append(task)
    bot.reply_to(message, '✅ Task added.')


@bot.message_handler(commands=['task_review'])
def task_review(message):
    if message.from_user.id != ADMIN_ID:
        return
    bot.send_message(message.chat.id, '📋 TASK MANAGEMENT\n' + ('\n'.join(tasks) if tasks else 'এখনো কোনো Task নেই।'))


@bot.message_handler(commands=['withdraw_review'])
def withdraw_review(message):
    if message.from_user.id == ADMIN_ID:
        bot.send_message(message.chat.id, '💳 Withdraw requests will need a persistent database and approval workflow.')


@bot.message_handler(func=lambda m: True)
def menu(message):
    uid = message.from_user.id
    user = get_user(uid)
    text = message.text

    if text == '📺 Watch Ads':
        bot.send_message(message.chat.id, '📺 এখনো কোনো verified ad যুক্ত করা হয়নি।')
    elif text == '📋 Daily Tasks':
        bot.send_message(message.chat.id, '📋 DAILY TASKS\n' + ('\n'.join(tasks) if tasks else 'এখনো কোনো Task নেই।'))
    elif text == '👥 Refer & Earn':
        bot.send_message(message.chat.id, f'👥 আপনার Telegram ID: {uid}\nReferral reward: ৳২০\nReferral system এখনো সম্পূর্ণ চালু নয়।')
    elif text == '💰 My Balance':
        bot.send_message(message.chat.id, f'💰 আপনার Balance: ৳{user["balance"]}')
    elif text == '💳 Withdraw':
        bot.send_message(message.chat.id, '💳 Withdraw system চালুর আগে payment verification যুক্ত করতে হবে।')
    elif text == '📜 Transaction History':
        history = user['history']
        bot.send_message(message.chat.id, '📜 Transaction History\n' + ('\n'.join(history) if history else 'কোনো transaction নেই।'))
    else:
        bot.send_message(message.chat.id, 'মেনু থেকে একটি অপশন নির্বাচন করুন।', reply_markup=main_menu())


print('FREE INCOME BD bot is running...')
bot.infinity_polling()
