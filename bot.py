import re
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import os

TOKEN = os.getenv("8000720518:AAE_LQOm5Ygc5-_0U4PBZaqnpOgdnylOdWQ")

PHONE_REGEX = r"^\+\d{10,15}$"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Data_Finder_Web 🔍\n"
        "Добро пожаловать в Data_Finder_Web 🔍\n\n"
        "Please send phone number in format:\n"
        "Пожалуйста, отправьте номер телефона в формате:\n"
        "+916387XXXXXX"
    )

async def handle_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    phone = update.message.text.strip()

    if not re.match(PHONE_REGEX, phone):
        await update.message.reply_text(
            "❌ Invalid format. Use +916387XXXXXX\n"
            "❌ Неверный формат. Используйте +916387XXXXXX"
        )
        return

    await update.message.reply_text(
        "🔍 Finding Gallery Details and Contact Details...\n"
        "🔍 Поиск данных галереи и контактной информации..."
    )

    # ⏱️ 5 seconds delay
    await asyncio.sleep(5)

    bitcoin_block = (
        "✅ DETAILS FOUND\n"
        "✅ ДАННЫЕ НАЙДЕНЫ\n\n"
        "To access gallery & contact details, payment is required.\n"
        "Для доступа к галерее и контактным данным требуется оплата.\n\n"
        "Pay using BTC or ETH.\n"
        "Оплатите с помощью BTC или ETH.\n\n"
        "BTC Address:\n"
        "BTC адрес:\n"
        "bc1q9x3d8w9k7f2m0a8z6c4n5r3e2y1u0iopasdfghjklqwertyuiop\n"
        "3f5a7c9d1b2e4f6a8c0d9e7f5a3b1c2d4e6f8a9b0c1d2e3f4\n\n"
        "Network: Bitcoin (BTC)\n"
        "Сеть: Биткоин (BTC)\n\n"
        "After successful payment, access will be granted automatically.\n"
        "После успешной оплаты доступ будет предоставлен автоматически."
    )

    await update.message.reply_text(bitcoin_block)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_phone))

    print("🤖 Data_Finder_Web bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
