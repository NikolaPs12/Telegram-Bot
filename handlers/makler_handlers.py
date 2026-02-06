# handlers/makler_handlers.py
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
import aiogram

import keyboard as kb
from makler import makler_monitor
from logic import clean_text

# Импортируем состояния из news_handlers
from .news_handlers import NewsState

router = Router()

category_list = [
    "https://makler.md/ru/computers-and-office-equipment/peripherals/monitors",
    "https://makler.md/ru/phones-and-communications/mobile-phones?list&currency_id=5&list=detail",
    "https://makler.md/ru/computers-and-office-equipment/desktops",
    "https://makler.md/ru/computers-and-office-equipment/laptops"
]

# ... остальной код без изменений ...
# Общая функция для отправки товаров
async def send_products(message: Message, state: FSMContext, step: int = 4, url: str = None):
    """
    Отправляет следующую порцию товаров.
    current_offset берется из FSMContext, new_offset = current_offset + step
    """
    # берём текущий offset из state (по умолчанию 0)
    data = await state.get_data()
    current_offset = data.get("offset", 0)
    # вычисляем новый offset
    new_offset = current_offset + step
    await state.update_data(offset=new_offset)

    # вызываем функцию с правильными аргументами
    product_list = makler_monitor(current_offset=current_offset, new_offset=new_offset, url=url)

    # формируем текст
    text_product = []
    for product in product_list:
        text_product.append(
            f"📦 {clean_text(product['title'])}\n"
            f"💰 Цена: {clean_text(product['price'])}\n"
            f"──────────────────\n"
            f"📄 {clean_text(product['descript'])}\n"
            f"🔗 {clean_text(product['link'])}\n"
            f"──────────────────\n"
        )

    final_text = "Вот объявления:\n\n" + "\n".join(text_product)
    await message.answer(final_text, reply_markup=kb.next_ad)

@router.message(F.text == "📢 Обьявления")
async def view_category(message: Message, state: FSMContext):
    await state.update_data(offset=0)
    await state.update_data(url_categories=None)
    text = "Выберите категорию"
    await message.answer(text, reply_markup=kb.catigories)

# handler для команды /monitors
@router.callback_query(F.data.startswith("category:"))
async def category_start(callback: CallbackQuery, state: FSMContext):
    url_num = callback.data.split(":")[1]
    url = category_list[int(url_num)]
    await state.update_data(offset=0)
    await state.update_data(url_categories=url)
    await send_products(message=callback.message, state=state, step=4, url=url)

# handler для кнопки next
@router.callback_query(F.data.startswith("next:"))
async def makler_ad(callback: CallbackQuery, state: FSMContext):
    try:
        # Пытаемся ответить сразу
        await callback.answer("Загрузка объявлений...")
    except aiogram.exceptions.TelegramBadRequest as e:
        if "query is too old" in str(e):
            # Просто выходим, если callback устарел
            return

    step = int(callback.data.split(":")[1])
    data = await state.get_data()
    await send_products(callback.message, state, step=step, url=data["url_categories"])

def register_handlers(dp):
    """Функция для регистрации всех хендлеров в диспетчере"""
    dp.include_router(router)