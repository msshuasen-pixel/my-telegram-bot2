import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

# 🔑 التوكن
TOKEN = "8640987603:AAHzbjfmop5mUwh8d_cyUcEz7BWnqArVKc4"

# 🎲 رموز عشوائية
icons = ["◒", "◑", "•"]

def r():
    return random.choice(icons)

# 🧠 حالة المستخدم
user_state = {}

# 🟢 واجهة البداية
first_menu = ReplyKeyboardMarkup(
    [
        ["✞ Welcome to my notebook ✞"]
    ],
    resize_keyboard=True
)

# 📚 المواد
main_menu = ReplyKeyboardMarkup(
    [
        [f"➭ رياضيـات {r()}", f"➭ فيزيـاء {r()}"],
        [f"➭ كيميـاء {r()}", f"➭ أحيـاء {r()}"],
        [f"➭ انكليـزي {r()}", f"➭ عربي {r()}"],
        [f"➭ افصل المـواد {r()}"],
        ["🔙 رجـوع"]
    ],
    resize_keyboard=True
)

# 🟣 Coming Soon
coming_menu = ReplyKeyboardMarkup(
    [
        [f"➭ Coming Soon {r()}"],
        ["🔙 رجـوع"]
    ],
    resize_keyboard=True
)

# 📖 الفصول حسب المادة
def get_chapter_menu(subject):

    if "رياضيـات" in subject:
        chapters = ["1", "2", "3", "4", "5"]

    elif "فيزيـاء" in subject:
        chapters = ["1", "2", "3", "4", "5", "6"]

    elif "كيميـاء" in subject:
        chapters = ["1", "2", "3", "4", "5"]

    elif "أحيـاء" in subject:
        chapters = ["1", "2", "3", "5"]

    elif "انكليـزي" in subject:
        chapters = ["1", "2", "3", "4", "5", "6"]

    else:
        chapters = ["1", "2", "3"]

    buttons = []
    row = []

    for ch in chapters:
        row.append(f"➭ الفصـل {ch} {r()}")

        if len(row) == 2:
            buttons.append(row)
            row = []

    if row:
        buttons.append(row)

    buttons.append(["🔙 رجـوع"])

    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

# 🚀 START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_name = update.message.from_user.first_name

    text = f"""
❲ 🙋🏼 ❳ اهلا بك {user_name} في

"بوت كعكي التعليمي"

❲ ⚠️ ❳ تابع التحديثات دائماً 🧏🏻‍♂️

❲❗️❗️❳ اضغط للدخول 👇🏻👇🏻
"""

    await update.message.reply_text(
        text,
        reply_markup=first_menu
    )

# 📩 التحكم
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.message.chat_id
    text = update.message.text

    # 🟢 دخول
    if text == "✞ Welcome to my notebook ✞":

        await update.message.reply_text(
            "📚 اختر المادة",
            reply_markup=main_menu
        )
        return

    # 🔙 رجوع
    if "رجـوع" in text:

        await update.message.reply_text(
            "📚 رجعت للقائمة الرئيسية",
            reply_markup=main_menu
        )
        return

    # 📦 افصل المواد
    if "افصل المـواد" in text:

        user_state[user_id] = "coming"

        await update.message.reply_text(
            "📦 اختر خيار:",
            reply_markup=coming_menu
        )
        return

    # 📚 المواد
    subjects = [
        "رياضيـات",
        "فيزيـاء",
        "كيميـاء",
        "أحيـاء",
        "انكليـزي",
        "عربي"
    ]

    for sub in subjects:

        if sub in text:

            user_state[user_id] = sub

            await update.message.reply_text(
                "📖 اختر الفصـل",
                reply_markup=get_chapter_menu(sub)
            )
            return

    # 📖 اختيار فصل
    if "الفصـل" in text:

        user_state[user_id] = "coming"

        await update.message.reply_text(
            "📦 تم فتح القسم",
            reply_markup=coming_menu
        )
        return

    # 🚧 Coming Soon
    if "Coming Soon" in text:

        await update.message.reply_text(
            "🚧 هذا القسم فارغ حالياً\nقد تتم إضافة محتوى قريباً 🔜",
            reply_markup=coming_menu
        )
        return

# 🚀 تشغيل البوت
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        handle_message
    )
)

print("Bot running...")

app.run_polling()