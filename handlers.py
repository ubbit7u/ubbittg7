from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import Message
from loader import bot
from config import ADMIN_ID
from keyboards import inline_kb, admin_user_kb
from models import get_request

router = Router()
@router.message(Command('start'))
async def start(message: Message):
    await message.answer('Здраствуйте! Здесь вы можете заказать консультацию или выбрать услугу от нашей компании. Если же вы не найдете нужное вам решение проблемы, вы можете выбрать "Другое" и подробно описать ваш запрос. После отправки ваших данных наш менеджер в течение суток перезвонит вам. Благодарим за выбор нашей компании!',
    reply_markup = inline_kb
                         )

@router.message(Command('get_id'))
async def get_id(message: Message):
    await message.answer(f'Ваш ID: {message.from_user.id}')


@router.message(Command('admin'))
async def admin_panel(message: Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer('Нету доступа')
        return
    request = get_request(10)

    if not request:
        await message.answer("Заявок пока что нету")
        return
    text = "Последние заявки:\n\n"
    for r in request:
        user_id, name, phone, comment, photo_id, action, created_at = r
        text += (
            f"{created_at}\n"
            f"{action}\n"
            f"{name}\n"
            f"{phone}\n"
            f"{comment}\n"
            f"{user_id}\n"
            f"{'-'*20}\n"
        )
        if photo_id:
            await bot.send_photo(
                ADMIN_ID,
                photo=photo_id,
                caption=text
            )
        else:
            await bot.send_message(
                ADMIN_ID,
                text,
            reply_markup = admin_user_kb(r["user_id"])
        )
    await message.answer(text)
