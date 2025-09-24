import os
import logging
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.enums import ChatType
from aiogram.filters import Command
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv("BOT_TOKEN")
if not API_TOKEN:
    raise ValueError("BOT_TOKEN not found in env")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(F.chat.type.in_({ChatType.GROUP, ChatType.SUPERGROUP}))
async def delete_inline_bot_messages(message: Message):
    if message.via_bot:
        try:
            await message.delete()
            logging.info(f"Deleted from {message.via_bot.username}")
        except Exception as e:
            logging.error(f"Error while deleting: {e}")

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.reply("Не пиши сюда, фрик")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
