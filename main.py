import asyncio
from aiogram import Dispatcher, Router
from loader import bot
from fsm import router as fsm_router
from config import BOT_TOKEN
import handlers
from models import create_tables

async def main():
    dp = Dispatcher()
    create_tables()

    dp.include_router(handlers.router)
    dp.include_router(fsm_router)


    await dp.start_polling(bot)
if __name__ == '__main__':
    asyncio.run(main())