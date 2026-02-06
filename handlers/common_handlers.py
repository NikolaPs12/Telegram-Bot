# handlers/common_handlers.py
from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message()
async def text_handler(message: Message):
    """Общий обработчик для всех текстовых сообщений"""
    await message.answer(
        f"Я новостной бот! Используйте команды:\n"
        f"/news - для получения новостей\n"
        f"/category - для просмотра товаров\n"
        f"/help - для справки"
    )

def register_handlers(dp):
    """Функция для регистрации общих хендлеров"""
    dp.include_router(router)