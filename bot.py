import telebot
import json
from telebot import apihelper

# پروکسی جدید
apihelper.proxy = {
    'http': 'socks5://144.124.227.90:10808',
    'https': 'socks5://144.124.227.90:10808'
}

TOKEN = '8275956678:AAHsZrOf4MP9Il-vKMBKGf6k6TOuxS2FVko'
bot = telebot.TeleBot(TOKEN)

SCORES_FILE = 'scores.json'

try:
    with open(SCORES_FILE, 'r', encoding='utf-8') as f:
        scores = json.load(f)
except FileNotFoundError:
    scores = {}

def save_scores():
    with open(SCORES_FILE, 'w', encoding='utf-8') as f:
        json.dump(scores, f, ensure_ascii=False, indent=4)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🌟 سلام! به ربات نمره‌دهی خوش اومدی 🌟\n\nبرای دیدن نمره‌ات، فقط یوزرنیم خودت رو با @ بفرست.\nمثال: @ali123")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    text = message.text.strip()
    user_id = message.from_user.id
    ADMIN_ID = 5691539503

    if user_id == ADMIN_ID and text.lower().startswith('set '):
        try:
            parts = text.split(' ', 2)
            target_username = parts[1].lstrip('@').lower()
            score = parts[2]
            scores[target_username] = score
            save_scores()
            bot.reply_to(message, f"✅ نمره ثبت/تغییر شد!\n@{target_username} → {score}")
        except:
            bot.reply_to(message, "❌ فرمت اشتباه!\nمثال: set @ali123 19.5")
        return

    if text.startswith('@'):
        username_check = text.lstrip('@').lower()
        if username_check in scores:
            bot.reply_to(message, f"🎯 نمره @{username_check}:\n{scores[username_check]}")
        else:
            bot.reply_to(message, f"😔 @{username_check} عزیز،\nهنوز نمره‌ای برات ثبت نشده.")
    else:
        bot.reply_to(message, "⚠️ لطفاً یوزرنیم رو با @ بفرست.\nمثال: @mohammad_78")

print("ربات در حال اجراست... 🚀")
bot.infinity_polling()
