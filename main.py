import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv
from keep_alive import keep_alive  # Для Replit

# Загружаем токен из .env
load_dotenv()
TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Прайс
PRICE_LIST = """
💰 <b>Наш прайс:</b>

💊 Морфин — 10$
💉 Героин — 12$
💊 Кодеин — 10$
💊 Оксикодон — 10$
💉 Фентанил — 10$
🌿 Марихуана — 13$
🌿 Гашиш — 20$
🍬 THC — 10$
⚡ Амфетамин — 10$
💎 Мефедрон — 20$
💎 Метамфетамин — 20$
❄ Кокаин — 15$
🎉 Экстази (MDMA) — 10$
🎨 ЛСД — 10$
🍄 Псилоцибиновые грибы — 10$
🌵 Мескалин (пейот) — 10$
💨 DMT — 10$
🔥 Спайс — 15$
💊 NBOMe — 10$
"""

# Клавиатура выбора стран
def get_country_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🇦🇿 Азербайджан", callback_data="country_AZ"),
         InlineKeyboardButton(text="🇦🇲 Армения", callback_data="country_AM")],
        [InlineKeyboardButton(text="🇧🇾 Беларусь", callback_data="country_BY"),
         InlineKeyboardButton(text="🇰🇿 Казахстан", callback_data="country_KZ")],
        [InlineKeyboardButton(text="🇰🇬 Киргизия", callback_data="country_KG"),
         InlineKeyboardButton(text="🇲🇩 Молдова", callback_data="country_MD")],
        [InlineKeyboardButton(text="🇷🇺 Россия", callback_data="country_RU"),
         InlineKeyboardButton(text="🇹🇯 Таджикистан", callback_data="country_TJ")],
        [InlineKeyboardButton(text="🇹🇲 Туркменистан", callback_data="country_TM")]
    ])

# Старт
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("🌍 <b>Выберите вашу страну:</b>", reply_markup=get_country_keyboard(), parse_mode="HTML")

# После выбора страны — отправка прайса
@dp.callback_query(lambda c: c.data.startswith("country_"))
async def country_selected(callback: types.CallbackQuery):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Связаться с продавцом", url="https://t.me/MasonGTF")],
        [InlineKeyboardButton(text="🔙 Назад к странам", callback_data="back_to_countries")]
    ])
    await callback.message.edit_text(PRICE_LIST, parse_mode="HTML", reply_markup=kb)
    await callback.answer()

# Кнопка "Назад к странам"
@dp.callback_query(lambda c: c.data == "back_to_countries")
async def back_to_countries(callback: types.CallbackQuery):
    await callback.message.edit_text("🌍 <b>Выберите вашу страну:</b>", parse_mode="HTML", reply_markup=get_country_keyboard())
    await callback.answer()

# Запуск бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    if os.getenv("REPLIT") == "1":  # Если на Replit
        keep_alive()
        asyncio.run(main())
    else:  # Локальный запуск
        asyncio.run(main())
