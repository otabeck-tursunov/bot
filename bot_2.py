from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

KeyboardButton
import asyncio

TOKEN = "8471072697:AAFVwa6Ki-Y8f7SuETEl74X8_-HCVB7Ty2A"
bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    """Asosiy menyu tugmalari"""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📊 Statistika"), KeyboardButton(text="⚙️ Sozlamalar")],
            [KeyboardButton(text="ℹ️ Ma'lumot"), KeyboardButton(text="❓ Yordam")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Menyudan tanlang..."  # Kiritish maydoni matni
    )
    await message.answer("Asosiy menyu:", reply_markup=keyboard)


async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
