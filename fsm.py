from aiogram.filters import Command, StateFilter
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram import Router, F, types, Bot
from aiogram.types import Message, ReplyKeyboardRemove
from keyboards import phone_kb, reply_kb, admin_user_kb
from config import ADMIN_ID
from models import add_request




router = Router()




class OrderForm(StatesGroup):
    action = State()
    order = State()
    name = State()
    phone = State()
    photo = State()
    comment = State()

class AdminReply(StatesGroup):
    waiting_text = State()




@router.callback_query(F.data == "order")
async def start_order_callback(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(user_id=callback.message.from_user.id)
    await state.set_state(OrderForm.action)
    await callback.message.answer('Выберите действие:',
                                  reply_markup=reply_kb)

    await callback.answer()

@router.message(OrderForm.action, F.text == 'Консультация')
async def choose_action(message: Message, state: FSMContext):
    action = message.text
    await state.update_data(action=action)
    await message.answer('Введите имя:',
                         reply_markup = ReplyKeyboardRemove())
    await state.set_state(OrderForm.name)


@router.message(OrderForm.action, F.text == 'Заказать услугу')
async def choose_action(message: Message, state: FSMContext):
    action = message.text
    await state.update_data(action=action)
    await message.answer('Введите имя:',
                         reply_markup = ReplyKeyboardRemove())
    await state.set_state(OrderForm.name)


@router.message(OrderForm.action, F.text == 'Другое')
async def choose_action(message: Message, state: FSMContext):
    action = message.text
    await state.update_data(action=action)
    await message.answer('Введите имя:',
                         reply_markup = ReplyKeyboardRemove())
    await state.set_state(OrderForm.name)



@router.message(OrderForm.name)
async def get_name(message: Message, state: FSMContext):
  if message.text.isalpha():
    name = message.text.capitalize()
    await state.update_data(name=message.text)
    await message.answer('Нажмите на кнопку ниже чтобы отправить ваш номер телефона:',
                         reply_markup = phone_kb)
    await state.set_state(OrderForm.phone)
  else:
      await message.answer('Пожалуйста используйте только буквы для имени')

@router.message(OrderForm.phone)
async def get_phone(message: Message, state: FSMContext):
    if message.contact:
        phone = message.contact.phone_number
    else:
        phone = message.text
        if not message.text.isdigit():
            await message.answer('Введите номер цифрами')
            return
        elif len(message.text) < 10:
            await message.answer('Длина номера не может быть меньше 10')
            return
    await state.update_data(phone=phone)
    await message.answer('Отправьте ваше одно фото',
    reply_markup = ReplyKeyboardRemove())
    await state.set_state(OrderForm.photo)

@router.message(OrderForm.photo, F.photo)
async def get_photo(message: Message, state: FSMContext):
    await state.update_data(photo_id=message.photo[-1].file_id)
    await message.answer('Оставьте ваш комментарий или пожелания'
                         )
    await state.set_state(OrderForm.comment)

@router.message(OrderForm.photo)
async def photo_wrong_type(message: Message, state: FSMContext):
    await message.answer('Пожалуйста, отправьте ваше фото')
    await state.set_state(OrderForm.photo)

@router.message(OrderForm.comment, F.text)
async def get_comment(message: Message, state: FSMContext):
    await state.update_data(comment=message.text)
    await finish_form(message,state)
async def finish_form(message: Message, state: FSMContext):
    data = await state.get_data()

    add_request(
        user_id=message.from_user.id,
        action=data.get('action'),
        name=data.get('name'),
        phone=data.get('phone'),
        comment=data.get('comment') or "_",
        photo_id=data.get('photo_id'),
        created_at=data.get('created_at')
    )

    caption_text = (f'Новая заявка:\n'
    f'{data.get('action')}\n'                
    f'Имя: {data.get('name')}\n'
    f'Телефон: {data.get('phone')}\n'
    f'комментарий: {message.text}'
    )
    await message.bot.send_photo(
        chat_id=ADMIN_ID,
        photo=data.get('photo_id'),
        caption=caption_text,
        reply_markup=admin_user_kb(message.from_user.id)
    )

    await message.answer('Спасибо! Ваша заявка принята и в ближайшее время наш менеджер вам ответит')
    await state.clear()

@router.callback_query(F.data.startswith("reply_to:"))
async def admin_reply_start(
    callback: types.CallbackQuery,
    state: FSMContext
):
    print("WHAT THE FUCK", callback.data)
    user_id = int(callback.data.split(":")[1])

    await state.clear()
    await state.update_data(user_id=user_id)
    await state.set_state(AdminReply.waiting_text)

    await callback.message.answer(
        "✍️ Введите сообщение клиенту:"
    )
    await callback.answer()

@router.message(
    AdminReply.waiting_text,
    F.from_user.id == ADMIN_ID
)
async def admin_send_to_user(
    message: Message,
    state: FSMContext
):
    data = await state.get_data()
    user_id = data.get("user_id")

    if not user_id:
        await message.answer("❌ Клиент не выбран")
        return

    await message.bot.send_message(
        chat_id=user_id,
        text=f"📩 Сообщение от администратора:\n\n{message.text}"
    )

    await message.answer("✅ Сообщение отправлено клиенту")
    await state.clear()


@router.message(Command('cancel'))
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('Отменено')

@router.message()
async def fallback(message: Message):
    await message.answer('Я не понимаю команду')


