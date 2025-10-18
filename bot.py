import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8471072697:AAFVwa6Ki-Y8f7SuETEl74X8_-HCVB7Ty2A"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Backend 38 botiga xush kelibsiz!")


@dp.message(Command('info'))
async def info(message: Message):
    await message.answer(
        "Guruh: Backend 38\n"
        "O'quvchilar: 4 nafar\n"
        "Ustoz: Otabek Tursunov"
    )


@dp.message(Command("sum"))
async def sum_handler(message: Message):
    try:
        args = message.text.split()[1:]
        if len(args) != 2:
            await message.answer("❌ Xato! To'g'ri format: /sum 5 3")
            return

        num1 = float(args[0])
        num2 = float(args[1])
        result = num1 + num2
        await message.answer(f"Natija: {result}")
    except (ValueError, IndexError):
        await message.answer("❌ Xato! To'g'ri format: /sum 5 3")


@dp.message()
async def echo(message: Message):
    await message.send_copy(chat_id=message.chat.id)


async def main():
    print("Bot ishlamoqda...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
