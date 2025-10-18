from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

TOKEN = "8471072697:AAFVwa6Ki-Y8f7SuETEl74X8_-HCVB7Ty2A"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Foydalanuvchilarning savatini saqlash
user_carts = {}

# Mahsulotlar ma'lumotlari
products = {
    "phone": {
        "iphone": {"name": "iPhone 15 Pro", "price": 12000000},
        "samsung": {"name": "Samsung S24", "price": 10000000}
    },
    "laptop": {
        "macbook": {"name": "MacBook Pro", "price": 25000000},
        "dell": {"name": "Dell XPS", "price": 18000000}
    },
    "headphone": {
        "airpods": {"name": "AirPods Pro", "price": 3000000},
        "sony": {"name": "Sony WH-1000", "price": 4000000}
    },
    "watch": {
        "apple": {"name": "Apple Watch", "price": 5000000},
        "samsung_w": {"name": "Galaxy Watch", "price": 3500000}
    }
}


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛍 Mahsulotlar"), KeyboardButton(text="🛒 Savat")],
            [KeyboardButton(text="ℹ️ Ma'lumot")]
        ],
        resize_keyboard=True
    )
    user_id = message.from_user.id
    if user_id not in user_carts:
        user_carts[user_id] = []
    await message.answer("🏪 Do'konimizga xush kelibsiz!", reply_markup=keyboard)


@dp.message(F.text == "🛍 Mahsulotlar")
async def products_handler(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Telefonlar", callback_data="cat_phone")],
        [InlineKeyboardButton(text="💻 Noutbuklar", callback_data="cat_laptop")],
        [InlineKeyboardButton(text="🎧 Quloqchinlar", callback_data="cat_headphone")],
        [InlineKeyboardButton(text="⌚️ Smart soatlar", callback_data="cat_watch")]
    ])
    await message.answer("📦 Kategoriyani tanlang:", reply_markup=keyboard)


@dp.callback_query(F.data.startswith("cat_"))
async def category_handler(callback: types.CallbackQuery):
    category = callback.data.split("_")[1]
    buttons = []

    for product_id, product_info in products[category].items():
        text = f"{product_info['name']} - {product_info['price']:,} so'm"
        buttons.append([InlineKeyboardButton(text=text, callback_data=f"prod_{category}_{product_id}")])

    buttons.append([InlineKeyboardButton(text="◀️ Orqaga", callback_data="back_to_categories")])
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)

    await callback.message.edit_text("Mahsulotni tanlang:", reply_markup=keyboard)
    await callback.answer()


@dp.callback_query(F.data.startswith("prod_"))
async def product_handler(callback: types.CallbackQuery):
    parts = callback.data.split("_")
    category = parts[1]
    product_id = parts[2]
    product = products[category][product_id]

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="➕ Savatga qo'shish", callback_data=f"add_{category}_{product_id}")],
        [InlineKeyboardButton(text="◀️ Orqaga", callback_data=f"cat_{category}")]
    ])

    text = f"📦 {product['name']}\n💰 Narxi: {product['price']:,} so'm"
    await callback.message.edit_text(text, reply_markup=keyboard)
    await callback.answer()


@dp.callback_query(F.data.startswith("add_"))
async def add_to_cart(callback: types.CallbackQuery):
    parts = callback.data.split("_")
    category = parts[1]
    product_id = parts[2]
    user_id = callback.from_user.id

    product = products[category][product_id]
    user_carts[user_id].append(product)

    await callback.answer(f"✅ {product['name']} savatga qo'shildi!", show_alert=True)


@dp.callback_query(F.data == "back_to_categories")
async def back_to_categories(callback: types.CallbackQuery):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Telefonlar", callback_data="cat_phone")],
        [InlineKeyboardButton(text="💻 Noutbuklar", callback_data="cat_laptop")],
        [InlineKeyboardButton(text="🎧 Quloqchinlar", callback_data="cat_headphone")],
        [InlineKeyboardButton(text="⌚️ Smart soatlar", callback_data="cat_watch")]
    ])
    await callback.message.edit_text("📦 Kategoriyani tanlang:", reply_markup=keyboard)
    await callback.answer()


@dp.message(F.text == "🛒 Savat")
async def cart_handler(message: types.Message):
    user_id = message.from_user.id
    cart = user_carts.get(user_id, [])

    if not cart:
        await message.answer("🛒 Savatingiz bo'sh")
        return

    text = "🛒 Sizning savatingiz:\n\n"
    total = 0

    for i, product in enumerate(cart, 1):
        text += f"{i}. {product['name']} - {product['price']:,} so'm\n"
        total += product['price']

    text += f"\n💰 Jami: {total:,} so'm"

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🗑 Savatni tozalash", callback_data="clear_cart")]
    ])

    await message.answer(text, reply_markup=keyboard)


@dp.callback_query(F.data == "clear_cart")
async def clear_cart(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    user_carts[user_id] = []
    await callback.message.edit_text("🗑 Savat tozalandi")
    await callback.answer()


@dp.message(F.text == "ℹ️ Ma'lumot")
async def info_handler(message: types.Message):
    await message.answer(
        "ℹ️ Bu mahsulotlar do'koni botidir.\n\nImkoniyatlar:\n- Mahsulotlarni ko'rish\n- Savatga qo'shish\n- Buyurtma berish")


async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
