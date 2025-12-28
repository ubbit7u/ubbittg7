from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


inline_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Оставить заявку', callback_data='order')]
     ])

phone_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='📱 Поделиться номером', request_contact=True)]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)


reply_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text='Консультация'), KeyboardButton(text='Заказать услугу')],
                    [KeyboardButton(text='Другое')],],
    resize_keyboard=True
)

def admin_user_kb(user_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
           [
                InlineKeyboardButton(
                   text="Написать клиенту",
                   callback_data=f"reply_to:{user_id}"

                )
           ]
       ]
    )