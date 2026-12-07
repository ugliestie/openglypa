from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from database.requests import *


def marker(flag):
    if flag == 1:
        return "✅"
    else:
        return "❌"


def kb_settings_main():
    inline_kb_list = [
        [InlineKeyboardButton(text="Генерация", callback_data="generate")],
        [InlineKeyboardButton(text="База данных", callback_data="chat_data")],
        [InlineKeyboardButton(text="Игнорируемые слова", callback_data="ignore_words")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_generate():
    inline_kb_list = [
        [InlineKeyboardButton(text="🥱 Лень", callback_data="generate_lazyness")],
        [InlineKeyboardButton(text="🖌 Типы контента", callback_data="generate_types")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="settings")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_generate_lazyness():
    inline_kb_list = [[InlineKeyboardButton(text="◀️ Назад", callback_data="generate")]]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_generate_types():
    inline_kb_list = [
        [
            InlineKeyboardButton(
                text="🔑 Команды", callback_data="generate_types_commands"
            )
        ],
        [
            InlineKeyboardButton(
                text="🤖 Автоматический вызов", callback_data="generate_types_automatic"
            )
        ],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="generate")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_generate_types_commands(settings):
    inline_kb_list = [
        [
            InlineKeyboardButton(
                text=f"Текст | {marker(settings['text'])}",
                callback_data="type_commands_text",
            ),
            InlineKeyboardButton(
                text=f"Топор 1+ | {marker(settings['topor'])}",
                callback_data="type_commands_topor",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Демотиваторы | {marker(settings['demotivators'])}",
                callback_data="type_commands_demotivators",
            ),
            InlineKeyboardButton(
                text=f"Мемы | {marker(settings['memes'])}",
                callback_data="type_commands_memes",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Опросы | {marker(settings['polls'])}",
                callback_data="type_commands_polls",
            ),
            InlineKeyboardButton(
                text=f"Хм... | {marker(settings['hm'])}",
                callback_data="type_commands_hm",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Затопить | {marker(settings['drown'])}",
                callback_data="type_commands_drown",
            ),
            InlineKeyboardButton(
                text=f"Взорвать | {marker(settings['nuke'])}",
                callback_data="type_commands_nuke",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Картинки с Safebooru | {marker(settings['booru'])}",
                callback_data="type_commands_booru",
            ),
        ],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="generate_types")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_generate_types_automatic(settings):
    inline_kb_list = [
        [
            InlineKeyboardButton(
                text=f"Текст | {marker(settings['text'])}",
                callback_data="type_automatic_text",
            ),
            InlineKeyboardButton(
                text=f"Топор 1+ | {marker(settings['topor'])}",
                callback_data="type_automatic_topor",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Демотиваторы | {marker(settings['demotivators'])}",
                callback_data="type_automatic_demotivators",
            ),
            InlineKeyboardButton(
                text=f"Мемы | {marker(settings['memes'])}",
                callback_data="type_automatic_memes",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Опросы | {marker(settings['polls'])}",
                callback_data="type_automatic_polls",
            ),
            InlineKeyboardButton(
                text=f"Реакции | {marker(settings['reactions'])}",
                callback_data="type_automatic_reactions",
            ),
        ],
        [
            InlineKeyboardButton(
                text=f"Стикеры | {marker(settings['stickers'])}",
                callback_data="type_automatic_stickers",
            ),
            InlineKeyboardButton(
                text=f"Гифки | {marker(settings['animations'])}",
                callback_data="type_automatic_animations",
            ),
        ],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="generate_types")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_ignore_words():
    inline_kb_list = [
        [
            InlineKeyboardButton(
                text="Добавить игнорируемые слова", callback_data="ignore_words_add"
            )
        ],
        [
            InlineKeyboardButton(
                text="Очистить игнорируемые слова", callback_data="ignore_words_delete"
            )
        ],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="settings")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_ignore_words_back():
    inline_kb_list = [
        [InlineKeyboardButton(text="◀️ Назад", callback_data="ignore_words")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_chat_data():
    inline_kb_list = [
        [
            InlineKeyboardButton(
                text="Удалить текстовую базу данных", callback_data="chat_data_text"
            )
        ],
        [
            InlineKeyboardButton(
                text="Удалить базу данных фотографий", callback_data="chat_data_images"
            )
        ],
        [
            InlineKeyboardButton(
                text="Удалить базу данных стикеров", callback_data="chat_data_stickers"
            )
        ],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="settings")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)


def kb_settings_chat_data_back():
    inline_kb_list = [[InlineKeyboardButton(text="◀️ Назад", callback_data="chat_data")]]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)
