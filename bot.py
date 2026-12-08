import os
import asyncio
from telegram import Bot

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = int(os.environ["CHAT_ID"])

# تم إزالة المسافات البادئة، وأضفنا \u200b (حرف غير مرئي) لكي لا يحظر تيليجرام الرسالة
POST = "لا حول ولا قوة إلا بالله.\u200b"

async def main():
    bot = Bot(token=TOKEN)
    try:
        await bot.send_message(chat_id=CHAT_ID, text=POST)
        print("✅ تم إرسال المنشور")
    except Exception as e:
        print(f"❌ حدث خطأ: {e}")

if __name__ == "__main__":
    asyncio.run(main())
