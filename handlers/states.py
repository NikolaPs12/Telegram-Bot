# states.py
from aiogram.fsm.state import State, StatesGroup

class NewsState(StatesGroup):
    offset = State()
    waiting_for_number = State()  # Состояние ожидания числа
    url_categories = State()