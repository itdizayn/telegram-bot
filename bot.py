from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8476450459:AAFqHhZOf-uOGixpDlENiDgW9mLjx-SMbVI"

ADMIN_ID = 8406284178  # sening admin ID

MENU = {
    "🍔 Burger": 25000,
    "🍕 Pizza": 45000,
    "🥤 Ichimlik": 10000
}

user_orders = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[k] for k in MENU.keys()]
    reply = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "Xush kelibsiz! Menyudan tanlang 👇",
        reply_markup=reply
    )

async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user = update.message.from_user

    if text in MENU:
        user_orders[user.id] = text

        confirm_keyboard = ReplyKeyboardMarkup(
            [["✅ Ha", "❌ Yo‘q"]],
            resize_keyboard=True
        )

        await update.message.reply_text(
            f"{text} tanlandi\nNarxi: {MENU[text]} so‘m\n\nTasdiqlaysizmi?",
            reply_markup=confirm_keyboard
        )

    elif text == "✅ Ha":
        product = user_orders.get(user.id, "Nomaʼlum")

        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=(
                f"🆕 YANGI BUYURTMA!\n"
                f"🍽 Mahsulot: {product}\n"
                f"👤 Foydalanuvchi: @{user.username}"
            )
        )

        await update.message.reply_text(
            "✅ Buyurtma qabul qilindi!\nTez orada bog‘lanamiz 😊"
        )

    elif text == "❌ Yo‘q":
        await update.message.reply_text(
            "❌ Bekor qilindi.\nQayta tanlang 👇",
            reply_markup=ReplyKeyboardMarkup(
                [[k] for k in MENU.keys()],
                resize_keyboard=True
            )
        )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu_handler))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
