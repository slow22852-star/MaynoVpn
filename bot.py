
import asyncio
import os

from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo
)

TOKEN = os.getenv("9050719463:AAGkm2Kc0loSTYj5Hn82yCF7bo4EYPSOlwo")
APP_URL = "https://slow22852-star.github.io/MaynoVpn/"

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть MaynoVpn",
                    web_app=WebAppInfo(url=APP_URL)
                )
            ]
        ]
    )

    await message.answer(
        "Добро пожаловать в MaynoVpn!\n\n"
        "Ваш личный VPN-сервис.\n"
        "Откройте приложение, чтобы продолжить работу.",
        reply_markup=keyboard
    )

@router.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "MaynoVpn — помощь\n\n"
        "/start — открыть главное меню\n"
        "/help — помощь\n\n"
        "Выдача VPN-ключей пока находится в разработке."
    )

async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN!")

    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    print("MaynoVpn Bot запущен")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
