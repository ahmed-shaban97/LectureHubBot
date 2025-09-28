import json
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler

TOKEN = "8142039381:AAEbY1T4DMnKbJK6jG7Xj5cQ7jsKUseOojE"


with open("data.json", "r", encoding="utf-8") as f:
    subjects = json.load(f)

# /start
def start(update, context):
    show_subjects(update.message)

def show_subjects(message):
    keyboard = [
        [InlineKeyboardButton(subjects[sub]["name"], callback_data=sub)]
        for sub in subjects
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    message.reply_text("اختر المادة:", reply_markup=reply_markup)

def show_lectures(query, subject_key):
    lectures = subjects[subject_key]["lectures"]
    keyboard = [
        [InlineKeyboardButton(lectures[lec]["name"], callback_data=lec)]
        for lec in lectures
    ]
    # زرار الرجوع
    keyboard.append([InlineKeyboardButton("⬅️ رجوع", callback_data="back_subjects")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    query.edit_message_text(
        text=f"اختر محاضرة من {subjects[subject_key]['name']}:",
        reply_markup=reply_markup
    )

# التعامل مع الاختيارات
def button(update, context):
    query = update.callback_query
    query.answer()
    data = query.data

    # رجوع لقائمة المواد
    if data == "back_subjects":
        query.edit_message_text("اختر المادة:")
        show_subjects(query.message)
        return

    # لو المستخدم اختار مادة
    if data in subjects:
        show_lectures(query, data)

    # لو المستخدم اختار محاضرة
    else:
        for subject in subjects:
            lectures = subjects[subject]["lectures"]
            if data in lectures:
                file_path = lectures[data]["file"]
                query.message.reply_document(open(file_path, "rb"))
                # بعد ما يفتح المحاضرة نرجعه تاني لقائمة المحاضرات
                show_lectures(query, subject)

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
