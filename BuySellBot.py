from telegram import Update
from telegram.ext import Application
import os
import asyncio

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_USER_ID = int(os.environ.get("ADMIN_USER_ID", 0))
WATCH_WORDS = [""]    # Enter words to watch for

# Replace with your group chat ID
GROUP_CHAT_ID = -1001234567890  # Must be a supergroup ID, negative number

async def check_recent_messages(app):
    chat = await app.bot.get_chat(GROUP_CHAT_ID)
    messages = await app.bot.get_chat_history(chat.id, limit=20)  # last 20 messages

    for msg in messages:
        if msg.text:
            text = msg.text.lower()
            for word in WATCH_WORDS:
                if word.lower() in text:
                    await app.bot.send_message(
                        chat_id=ADMIN_USER_ID,
                        text=f"⚡ Found '{word}' in {chat.title}:\n\n{msg.text}"
                    )
                    break

async def main():
    app = Application.builder().token(BOT_TOKEN).build()
    await check_recent_messages(app)

if __name__ == "__main__":
    asyncio.run(main())
