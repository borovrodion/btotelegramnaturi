import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters

TOKEN = "8476618316:AAGY-CNnsHxneE0SfuzLw21WphTmktiyJS0"

number_game = {}

quiz_questions = [
    ("Столиця Франції?", "париж"),
    ("2 + 2 = ?", "4"),
    ("Найбільший океан?", "тихий")
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🎯 Вгадай число"],
        ["✂️ Камінь Ножиці Папір"],
        ["🧠 Вікторина"]
    ]

    await update.message.reply_text(
        "Вибери гру:",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    g = context.user_data.get("guess", 0)
    r = context.user_data.get("rps", 0)
    q = context.user_data.get("quiz", 0)

    await update.message.reply_text(
        f"🏆 Твоя статистика:\n"
        f"🎯 Вгадай число: {g}\n"
        f"✂️ Камінь Ножиці Папір: {r}\n"
        f"🧠 Вікторина: {q}"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    user_id = update.message.from_user.id

    # 🎯 Вгадай число
    if text == "🎯 вгадай число":
        number_game[user_id] = random.randint(1, 10)
        await update.message.reply_text("Я загадав число від 1 до 10!")

    elif text.isdigit() and user_id in number_game:
        if int(text) == number_game[user_id]:
            context.user_data["guess"] = context.user_data.get("guess", 0) + 1
            await update.message.reply_text("🎉 Ти вгадав!")
            del number_game[user_id]
        else:
            await update.message.reply_text("❌ Ні, спробуй ще")

    # ✂️ Камінь Ножиці Папір
    elif text == "✂️ камінь ножиці папір":
        keyboard = [["камінь", "ножиці", "папір"]]
        await update.message.reply_text(
            "Обери:",
            reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        )

    elif text in ["камінь", "ножиці", "папір"]:
        bot = random.choice(["камінь", "ножиці", "папір"])

        if text == bot:
            result = "Нічия"
        elif (text == "камінь" and bot == "ножиці") or \
             (text == "ножиці" and bot == "папір") or \
             (text == "папір" and bot == "камінь"):
            result = "Ти виграв 🎉"
            context.user_data["rps"] = context.user_data.get("rps", 0) + 1
        else:
            result = "Бот виграв 🤖"

        await update.message.reply_text(f"Бот: {bot}\n{result}")

    # 🧠 Вікторина
    elif text == "🧠 вікторина":
        question, answer = random.choice(quiz_questions)
        context.user_data["quiz_answer"] = answer
        await update.message.reply_text(question)

    elif "quiz_answer" in context.user_data:
        if text == context.user_data["quiz_answer"]:
            context.user_data["quiz"] = context.user_data.get("quiz", 0) + 1
            await update.message.reply_text("✅ Правильно!")
        else:
            await update.message.reply_text("❌ Неправильно")

        del context.user_data["quiz_answer"]

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("stats", stats))
app.add_handler(MessageHandler(filters.TEXT, handle_message))

print("Бот запущено")

app.run_polling()