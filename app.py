from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv, find_dotenv
import os
import asyncio
from handlers.user_private import router

load_dotenv(find_dotenv())

TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise ValueError("TOKEN не знайдено у .env файлі")

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("End of work")
