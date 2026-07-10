import asyncio
import logging

from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.filters import Command
from src.handlers import router
from config import BOT_TOKEN
from db.database import init_db
from aiogram.fsm.storage.memory import MemoryStorage

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())       # обработчик входящих обновлений

# @dp.message(CommandStart())
# async def cmd_start(message: Message):
#     await message.answer('Привет! Я бот которого создали для обучения и понимания того как работают боты')

async def main():
    init_db()
    await bot.delete_webhook(drop_pending_updates=True)
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())     # для запуска асинк функции
