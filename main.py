import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

BOT_TOKEN = '8955050966:AAHJ4E2qlEZMlyTUvAu2jR1lTK1pmHk-UDY'
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🚀 О проекте"), KeyboardButton(text="📞 Контакты")]
    ],
    resize_keyboard=True # Кнопки будут аккуратными, а не на пол-экрана
)
# Обработка команды /start
@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! Я твой первый Telegram-бот. Выбери действие на кнопках ниже:",
        reply_markup=main_keyboard
    )

# Обработка кнопки "О проекте"
@dp.message(F.text == "🚀 О проекте")
async def about_project(message: Message):
    await message.answer("Этот бот написан на Python с использованием библиотеки aiogram 3!")

# Обработка кнопки "Контакты"
@dp.message(F.text == "📞 Контакты")
async def contacts(message: Message):
    await message.answer("Связаться с создателем: @your_username")

# Запуск процесса пуллинга (опроса серверов Telegram)
async def main():
    print("Бот успешно запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
