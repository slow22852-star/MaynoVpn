
import asyncio
import logging
import os
from html import escape

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
    BotCommand,
)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
APP_URL = "https://slow22852-star.github.io/MaynoVpn/"
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "").strip().lstrip("@")

logging.basicConfig(level=logging.INFO)

router = Router()


def main_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть MaynoVpn",
                    web_app=WebAppInfo(url=APP_URL)
                )
            ],
            [
                InlineKeyboardButton(
                    text="Помощь",
                    callback_data="help"
                )
            ]
        ]
    )


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "<b>MaynoVpn</b>\n\n"
        "Добро пожаловать в MaynoVpn!\n\n"
        "Это ваш личный центр управления VPN-сервисом.\n\n"
        "Откройте приложение, чтобы продолжить.\n\n"
        "Для просмотра команд используйте /help.",
        reply_markup=main_keyboard(),
        parse_mode="HTML"
    )


@router.message(Command("help"))
async def help_command(message: Message):
    text = (
        "<b>MaynoVpn — центр помощи</b>\n\n"
        "<b>Основные команды:</b>\n\n"
        "/start — главное меню.\n"
        "/help — эта справка.\n"
        "/profile — информация о профиле.\n"
        "/key — информация о VPN-ключе.\n"
        "/status — состояние сервиса.\n"
        "/support — связь с поддержкой.\n\n"
        "<b>Как начать?</b>\n"
        "1. Откройте главное меню через /start.\n"
        "2. Нажмите «Открыть MaynoVpn».\n"
        "3. Следуйте инструкциям приложения.\n\n"
        "<b>Важно:</b>\n"
        "Система VPN-ключей и подключение к серверам "
        "пока находятся в разработке.\n\n"
        "MaynoVpn Support"
    )

    await message.answer(text, parse_mode="HTML")


@router.message(Command("profile"))
async def profile_command(message: Message):
    user = message.from_user

    username = (
        f"@{escape(user.username)}"
        if user.username
        else "Не установлен"
    )

    name = escape(user.full_name)

    await message.answer(
        "<b>Ваш профиль MaynoVpn</b>\n\n"
        f"<b>Имя:</b> {name}\n"
        f"<b>Username:</b> {username}\n"
        f"<b>ID:</b> <code>{user.id}</code>\n\n"
        "Статус аккаунта: активен.",
        parse_mode="HTML"
    )


@router.message(Command("key"))
async def key_command(message: Message):
    await message.answer(
        "<b>Ваш VPN-ключ</b>\n\n"
        "Система выдачи VPN-конфигураций пока разрабатывается.\n\n"
        "Когда подключим VPN-серверы, здесь можно будет "
        "получать и управлять своими ключами.",
        parse_mode="HTML"
    )


@router.message(Command("status"))
async def status_command(message: Message):
    await message.answer(
        "<b>Статус MaynoVpn</b>\n\n"
        "<b>Telegram-бот:</b> работает.\n"
        "<b>Приложение:</b> доступно.\n"
        "<b>VPN-серверы:</b> ещё не подключены.\n"
        "<b>Выдача ключей:</b> в разработке.",
        parse_mode="HTML"
    )


@router.message(Command("support"))
async def support_command(message: Message):
    if SUPPORT_USERNAME:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="Написать в поддержку",
                        url=f"https://t.me/{SUPPORT_USERNAME}"
                    )
                ]
            ]
        )

        await message.answer(
            "Связаться с поддержкой MaynoVpn можно здесь:",
            reply_markup=keyboard
        )
    else:
        await message.answer(
            "<b>Поддержка MaynoVpn</b>\n\n"
            "Контакт поддержки пока не настроен.\n"
            "Мы добавим его позже.",
            parse_mode="HTML"
        )


@router.callback_query(lambda callback: callback.data == "help")
async def help_callback(callback):
    await callback.message.answer(
        "Для просмотра справки используйте команду /help."
    )
    await callback.answer()


async def main():
    if not TOKEN:
        raise RuntimeError(
            "Не задан BOT_TOKEN! Проверьте файл .env."
        )

    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    await bot.set_my_commands([
        BotCommand(command="start", description="Главное меню"),
        BotCommand(command="help", description="Помощь"),
        BotCommand(command="profile", description="Мой профиль"),
        BotCommand(command="key", description="Мой VPN-ключ"),
        BotCommand(command="status", description="Статус сервиса"),
        BotCommand(command="support", description="Поддержка"),
    ])

    logging.info("MaynoVpn Bot запущен")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
