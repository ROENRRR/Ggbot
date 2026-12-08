import os
import asyncio
from telegram import Bot

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = int(os.environ["CHAT_ID"])

from datetime import datetime
time_now = datetime.now().strftime("%Y-%m-%d %H:%M")
POST = f"لا حول ولا قوة إلا بالله.\n🕒 {time_now}"

async def main():
    bot = Bot(token=TOKEN)
    await bot.send_message(chat_id=CHAT_ID, text=POST)
    print("✅ تم إرسال المنشور")

if __name__ == "__main__":
    asyncio.run(main())
