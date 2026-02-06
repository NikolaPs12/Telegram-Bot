# main.py
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from handlers import news_handlers, makler_handlers, common_handlers
from config import BOT_TOKEN

async def main():
    bot = Bot(token=BOT_TOKEN)
    
    # Важно: передаем storage в Dispatcher
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Регистрируем хендлеры в правильном порядке:
    # 1. Специфичные команды (news, category)
    news_handlers.register_handlers(dp)
    makler_handlers.register_handlers(dp)
    
    # 2. Общий обработчик (должен быть ПОСЛЕДНИМ)
    common_handlers.register_handlers(dp)

    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())