from aiogram import Bot, Dispatcher
import asyncio
import logging
from config import BOT_TOKEN


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s %(message)s"
    )

    bot = Bot(token=BOT_TOKEN)  # подключаемся к Telegram
    dp = Dispatcher()  # создаем диспетчер

    await dp.start_polling(bot)  # запускаем polling


if __name__ == "__main__":
    asyncio.run(main())