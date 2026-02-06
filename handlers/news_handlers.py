# handlers/news_handlers.py
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.state import State, StatesGroup  # Импортируем здесь

import keyboard as kb
from logic import fetch_telegram_news

router = Router()

# Создаем состояния (FSM - Finite State Machine) прямо здесь
class NewsState(StatesGroup):
    offset = State()
    waiting_for_number = State()  # Состояние ожидания числа
    url_categories = State()

# Хранилище для новостей (чтобы не парсить каждый раз)
user_news_cache = {}



@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Привет! Я бот показывающий обьявление на барахолке макле и так же последние новости Млдовы.", reply_markup=kb.menu)

@router.message(Command("help"))
async def help_handler(message: Message):
    help_text = """
📚 <b>Доступные команды:</b> 

/news - получить список новостей и выбрать конкретную
/cancel - отменить текущее действие
/category - просмотр товаров с makler.md
/help - показать это сообщение

<b>Как пользоваться:</b>
1. Отправьте /news
2. Бот покажет список новостей
3. Введите номер новости (от 1 до 15)
4. Бот отправит выбранную новость
"""
    await message.answer(help_text, parse_mode='HTML')

@router.message(Command("cancel"))
async def cancel_handler(message: Message, state: FSMContext):
    """
    Обработчик команды отмены
    """
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("ℹ️ Нечего отменять.")
        return
    
    # Очищаем кэш для пользователя
    user_id = message.from_user.id
    if user_id in user_news_cache:
        del user_news_cache[user_id]
    
    await state.clear()
    await message.answer(
        "❌ Выбор новости отменен.",
        reply_markup=ReplyKeyboardRemove()
    )

@router.message(F.text == "📰 Новости")
async def news_handler(message: Message, state: FSMContext):
    """
    Обработчик команды /news
    """
    # Проверяем, не находится ли пользователь уже в состоянии ожидания
    current_state = await state.get_state()
    if current_state == NewsState.waiting_for_number:
        await message.answer("⚠️ Вы уже находитесь в процессе выбора новости. Введите номер или /cancel для отмены.")
        return
    
    await message.answer("🔄 Загружаю новости...")
    
    try:
        # Получаем новости
        all_news = list(fetch_telegram_news(batches=1, initial_news_count=15))
        
        if not all_news:
            await message.answer("⚠️ Не удалось получить новости. Попробуйте позже.")
            return
        
        # Сохраняем новости в кэш для этого пользователя
        user_id = message.from_user.id
        user_news_cache[user_id] = all_news
        
        # Показываем доступные новости
        news_list_text = "📰 <b>Список доступных новостей:</b>\n\n"
        for i, news in enumerate(all_news[:15], 1):  # Показываем только первые 15
            # Извлекаем заголовок из HTML для отображения
            if '<b>' in news:
                try:
                    title = news.split('<b>')[1].split('</b>')[0]
                except:
                    title = f"Новость {i}"
            else:
                title = f"Новость {i}"
            news_list_text += f"{i}. {title[:50]}...\n"
        
        news_list_text += "\n📝 <b>Введите номер новости (от 1 до 15):</b>\n"
        news_list_text += "<i>Или /cancel для отмены</i>"
        
        await message.answer(news_list_text, parse_mode='HTML')
        
        # Устанавливаем состояние ожидания числа
        await state.set_state(NewsState.waiting_for_number)
        
    except Exception as e:
        await message.answer(f"❌ Ошибка при получении новостей: {str(e)}")

@router.message(NewsState.waiting_for_number)
async def news_number_handler(message: Message, state: FSMContext):
    """
    Обработчик ввода числа пользователем
    """
    user_id = message.from_user.id
    
    # Проверяем, есть ли новости в кэше
    if user_id not in user_news_cache:
        await message.answer("❌ Сначала вызовите команду /news")
        await state.clear()
        return
    
    # Проверяем, не является ли сообщение командой
    if message.text.startswith('/'):
        return  # Пропускаем команды, их обработают другие хендлеры
    
    try:
        # Пытаемся преобразовать ввод в число
        news_number = int(message.text.strip())
        
        # Проверяем диапазон
        if 1 <= news_number <= 15:
            all_news = user_news_cache[user_id]
            
            # Проверяем, есть ли новость с таким номером
            if news_number <= len(all_news):
                # Отправляем выбранную новость
                await message.answer(
                    all_news[news_number - 1],
                    parse_mode='HTML'
                )
                
                # Предлагаем выбрать еще или завершить
                await message.answer(
                    "✅ Чтобы выбрать другую новость, введите новый номер (1-15)\n"
                    "Или /cancel для завершения"
                )
            else:
                await message.answer(f"❌ Новость с номером {news_number} не найдена. "
                                   f"Доступно новостей: {len(all_news)}")
        else:
            await message.answer("❌ Пожалуйста, введите число от 1 до 15.")
            
    except ValueError:
        await message.answer("❌ Пожалуйста, введите корректное число (от 1 до 15).")
    except Exception as e:
        await message.answer(f"❌ Произошла ошибка: {str(e)}")

# УБИРАЕМ этот общий обработчик из news_handlers.py
# @router.message()
# async def text_handler(message: Message):
#     await message.answer(f"Я новостной бот! Используйте команды:\n/news - для получения новостей\n/help - для справки")

def register_handlers(dp):
    """Функция для регистрации всех хендлеров в диспетчере"""
    dp.include_router(router)