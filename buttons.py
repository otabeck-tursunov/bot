import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, ReplyKeyboardMarkup, \
    KeyboardButton

bot = Bot(token="8471072697:AAFVwa6Ki-Y8f7SuETEl74X8_-HCVB7Ty2A")
dp = Dispatcher()


contact_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True)],
        [KeyboardButton(text="📍 Lokatsiyani yuborish", request_location=True)]
    ],
    resize_keyboard=True,
    one_time_keyboard=True  # Tugma bosilgandan keyin yashirish
)

@dp.message(Command("contact"))
async def request_contact(message: Message):
    await message.answer("Telefon raqamingizni yuboring:", reply_markup=contact_kb)

@dp.message(F.contact)
async def contact_handler(message: Message):
    """Telefon raqami qabul qilish"""
    phone = message.contact.phone_number
    await message.answer(f"✅ Telefon raqamingiz qabul qilindi: {phone}")

@dp.message(F.location)
async def location_handler(message: Message):
    """Lokatsiya qabul qilish"""
    lat = message.location.latitude
    lon = message.location.longitude
    await message.answer(f"✅ Lokatsiya qabul qilindi:\n📍 {lat}, {lon}")


# @dp.message(CommandStart())
# async def start(message: Message):
#     menu_buttons = InlineKeyboardMarkup(
#         inline_keyboard=[
#             [InlineKeyboardButton(text="O'zbekcha", callback_data="uz")],
#             [InlineKeyboardButton(text="English", callback_data="en")],
#             [InlineKeyboardButton(text="Русский", callback_data="ru")],
#         ],
#
#
#     )
#
#     await message.answer("Assalomu alaykum! Backend 38 botiga xush kelibsi! \n"
#                          "Kerakli tilni tanlang:", reply_markup=menu_buttons)
#
#
# @dp.callback_query(F.data == "uz")
# async def uz_handler(callback: CallbackQuery):
#     await callback.message.answer("Bot interfeysi o'zbek tiliga o'zgartirildi!")
#     await callback.answer("test", cache_time=3, show_alert=True)
#
#
# @dp.callback_query(F.data == "en")
# async def uz_handler(callback: CallbackQuery):
#     await callback.message.answer("The bot interface has been changed to English!")
#
#
# @dp.callback_query(F.data == "ru")
# async def uz_handler(callback: CallbackQuery):
#     await callback.message.answer("Интерфейс бота изменен на русский!")






async def main():
    print("Bot ishlamoqda...")
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
