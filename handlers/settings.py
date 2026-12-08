import os
import re

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message, User

from database.requests import *
from keyboards.settings import *

router = Router()


class Settings(StatesGroup):
    waiting_for_lazyness = State()
    waiting_for_ignore_words = State()


@router.callback_query(F.data == "generate")
async def process_callback_generate(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        await callback.message.edit_text(
            text="⚙️ Настройки генерации", reply_markup=kb_settings_generate()
        )
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data == "generate_lazyness")
async def process_callback_generate_lazyness(
    callback: CallbackQuery, state: FSMContext
):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        await callback.message.edit_text(
            text="🥱 Управление ленью бота\n"
            f"На данный момент бот ленится писать в {(await get_automatic_generations(callback.message.chat.id))['lazyness']}% случаев\n"
            "Ответьте значением от 0 до 100 чтобы изменить лень бота в процентах\n",
            reply_markup=kb_settings_generate_lazyness(),
        )
        await state.set_state(Settings.waiting_for_lazyness.state)
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.message(Settings.waiting_for_lazyness)
async def lazyness_chosen(message: Message, state: FSMContext):
    if (
        message.text
        and (message.text).isdigit()
        and int(message.text) >= 0
        and int(message.text) <= 100
    ):
        await update_lazyness(int(message.text), message.chat.id)
        await message.reply(
            text="🥱 Лень бота изменена!", reply_markup=kb_settings_generate_lazyness()
        )
        await state.clear()


@router.callback_query(F.data.startswith("generate_types"))
async def process_callback_generate_types_choose(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        if callback.data == "generate_types":
            await callback.message.edit_text(
                text="⚙️ Настройки типов контента, отправляемых ботом",
                reply_markup=kb_settings_generate_types(),
            )
        elif callback.data == "generate_types_commands":
            await callback.message.edit_text(
                text="⚙️ Настройки типов контента, который присылает бот с помощью команд",
                reply_markup=kb_settings_generate_types_commands(
                    await get_commands_settings(callback.message.chat.id)
                ),
            )
        elif callback.data == "generate_types_automatic":
            await callback.message.edit_text(
                text="⚙️ Настройки типов контента, который присылает бот автоматически",
                reply_markup=kb_settings_generate_types_automatic(
                    await get_automatic_settings(callback.message.chat.id)
                ),
            )
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data.startswith("type"))
async def process_callback_generate_types(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        if type(callback.data) is str:
            select: re.Match[str] = re.search(r"type_(\w+)_(\w+)", callback.data)  # ty: ignore[invalid-assignment]
            type_setting: str = select.group(1)
            kind_setting: str = select.group(2)
            if type_setting == "commands":
                setting = await get_commands_settings(callback.message.chat.id)
            elif type_setting == "automatic":
                setting = await get_automatic_settings(callback.message.chat.id)

            await set_setting(
                type_setting,
                kind_setting,
                not (setting[kind_setting]),
                callback.message.chat.id,
            )

            if type_setting == "commands":
                await callback.message.edit_text(
                    text="⚙️ Настройки типов контента, который присылает бот с помощью команд",
                    reply_markup=kb_settings_generate_types_commands(
                        await get_commands_settings(callback.message.chat.id)
                    ),
                )
            elif type_setting == "automatic":
                await callback.message.edit_text(
                    text="⚙️ Настройки типов контента, который присылает бот автоматически",
                    reply_markup=kb_settings_generate_types_automatic(
                        await get_automatic_settings(callback.message.chat.id)
                    ),
                )
            else:
                return
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data == "ignore_words")
async def process_callback_ignore_words(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        await callback.message.edit_text(
            text="🚫 Управление игнорируемыми словами",
            reply_markup=kb_ignore_words(),
        )
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data == "ignore_words_add")
async def process_callback_ignore_words_control(
    callback: CallbackQuery, state: FSMContext
):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        await callback.message.edit_text(
            text="🚫 Управление игнорируемыми словами\n"
            "Ответьте игнорируемыми строчками через запятую",
            reply_markup=kb_settings_ignore_words_back(),
        )
        await state.set_state(Settings.waiting_for_ignore_words.state)
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.message(Settings.waiting_for_ignore_words)
async def state_update_ignore_words(message: Message, state: FSMContext):
    from utils.chat_data import write_ban_words

    if message.text:
        await write_ban_words(message.text, message.chat.id)
        await message.reply(
            text="Игнорируемые слова обновлены!",
            reply_markup=kb_settings_ignore_words_back(),
        )
        await state.clear()


@router.callback_query(F.data == "ignore_words_delete")
async def process_callback_ignore_words_update_confirmation(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        try:
            os.remove(f"chats/{callback.message.chat.id}/ban.txt")
            await callback.message.edit_text(
                text="Игнорируемые слова удалены!",
                reply_markup=kb_settings_ignore_words_back(),
            )
        except FileNotFoundError:
            await callback.message.edit_text(
                text="Файла с игнориуемыми словами нет, удалять было нечего",
                reply_markup=kb_settings_ignore_words_back(),
            )
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data == "chat_data")
async def process_callback_chat_data(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        await callback.message.edit_text(
            text="🗄️ Управление базами данных чата", reply_markup=kb_settings_chat_data()
        )
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data.startswith("chat_data_"))
async def process_callback_ignore_words_update(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        if callback.data == "chat_data_text":
            path = f"chats/{callback.message.chat.id}/text.txt"
            message = "текста"
        if callback.data == "chat_data_images":
            path = f"chats/{callback.message.chat.id}/images.txt"
            message = "изображений"
        if callback.data == "chat_data_stickers":
            path = f"chats/{callback.message.chat.id}/stickers.txt"
            message = "стикеров"
        try:
            os.remove(path)
            await callback.message.edit_text(
                text=f"База данных {message} удалена!",
                reply_markup=kb_settings_chat_data_back(),
            )
        except FileNotFoundError:
            await callback.message.edit_text(
                text=f"Базы данных {message} нет, удалять было нечего",
                reply_markup=kb_settings_chat_data_back(),
            )
    else:
        await callback.answer("Вы не вызывали данные настройки")


@router.callback_query(F.data == "settings")
async def process_callback_settings(callback: CallbackQuery):
    if (
        type(callback.message) is Message
        and type(callback.message.reply_to_message) is Message
        and type(callback.message.reply_to_message.from_user) is User
        and callback.from_user.id == callback.message.reply_to_message.from_user.id
    ):
        await callback.message.edit_text(
            text="⚙️ Настройки Openglypa", reply_markup=kb_settings_main()
        )
    else:
        await callback.answer("Вы не вызывали данные настройки")
