from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton

next_ad = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Следующие 3 объявления', callback_data="next:3")]
    ]
)

catigories = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Мониторы', callback_data="category:0"),
         InlineKeyboardButton(text='Телефоны', callback_data="category:1")],
        [InlineKeyboardButton(text='Компьютеры', callback_data="category:2"),
         InlineKeyboardButton(text='Ноутбуки', callback_data="category:3")]
    ]
)

menu = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="📢 Обьявления")],
                                      [KeyboardButton(text="📰 Новости")]], resize_keyboard=True)
