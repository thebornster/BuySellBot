from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_USER_ID = int(os.environ.get("ADMIN_USER_ID", 0))
WATCH_WORDS = ["router", "modem"]  # Add all words you want to watch

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        msg_text = update.message.text.lower()
        for word in WATCH_WORDS:
            if word.lower() in msg_text:
                await context.bot.send_message(
                    chat_id=ADMIN_USER_ID,
                    text=f"⚡ Found '{word}' in {update.message.chat.title}:\n\n{update.message.text}"
                )
                break

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()

