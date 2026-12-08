import logging
import os
import random
import re

from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import StateFilter
from aiogram.types import BufferedInputFile, Message, ReactionTypeEmoji
from aiogram_media_group import media_group_handler

logger = logging.getLogger(__name__)

router = Router()

link_pattern = re.compile(
    r"http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*(),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+"
)
commands_pattern = re.compile(r"h j [a-z] [a-z]+|h j [a-z] \d+\Z")


class CantDownloadFileException(Exception):
    pass


def chance_hit(percent):
    return random.random() * 100 <= 100 - percent


@router.message(StateFilter(None), F.media_group_id)
@media_group_handler
async def handle_albums(group: list[Message]):
    from utils.chat_data import write_images, write_words

    if (group[0].chat.type == "group" or group[0].chat.type == "supergroup") and (
        group[0].from_user is None or group[0].from_user.is_bot
    ) is False:
        for msg in group:
            if msg.photo:
                await write_images(group[0].chat.id, msg.photo[-1].file_id)
            if (
                msg.caption is not None
                and not re.findall(link_pattern, msg.caption)
                and not re.findall(commands_pattern, msg.caption)
            ):
                await write_words(msg.caption, group[0].chat.id)
    else:
        return


@router.message(StateFilter(None))
async def handle_single(message: Message):
    from database.requests import get_automatic_generations
    from handlers.errors import handle_rights
    from utils.chat_data import (
        delete_animation,
        delete_sticker,
        random_image,
        read_animations,
        read_stickers,
        write_animations,
        write_images,
        write_stickers,
        write_words,
    )
    from utils.images import generate_demotivator, generate_meme
    from utils.text import generate_sentence, generate_sentences
    from utils.topor import generate_topor

    if (
        message.bot
        and (message.chat.type == "group" or message.chat.type == "supergroup")
        and (message.from_user is None or message.from_user.is_bot is False)
    ):
        if not os.path.exists("chats"):
            os.mkdir("chats")
        if not os.path.exists(f"chats/{message.chat.id}"):
            os.mkdir(f"chats/{message.chat.id}")

        generation = await get_automatic_generations(message.chat.id)
        set_generations = [
            i[0] for i in list(generation.items())[1:] if generation.get(i[0]) == True
        ]
        if (
            set_generations
            and generation["lazyness"] != 100
            and chance_hit(generation["lazyness"])
        ):
            choice = random.choice(set_generations)
            if choice == "text":
                gen_message = await generate_sentence(message.chat.id, size=2)
                await message.answer(gen_message)
            elif choice == "topor":
                try:
                    topor = await generate_topor(
                        message.chat.id,
                        await random_image(message.chat.id, message.bot),
                    )
                    await message.answer_photo(
                        photo=BufferedInputFile(topor[1], filename="topor.jpg"),
                        caption=topor[0],
                    )
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e):
                        await handle_rights(message, "automatic", "topor")
                except Exception as e:
                    logger.warning(
                        f"Ошибка при автоматической генерации Топор 1+: {e!s}"
                    )
            elif choice == "demotivator":
                try:
                    demotivator = await generate_demotivator(
                        message.chat.id,
                        await random_image(message.chat.id, message.bot),
                    )
                    await message.answer_photo(
                        photo=BufferedInputFile(demotivator, filename="demotivator.jpg")
                    )
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e):
                        await handle_rights(message, "automatic", "demotivators")
                except Exception as e:
                    logger.warning(
                        f"Ошибка при автоматической генерации демотиватора: {e!s}"
                    )
            elif choice == "memes":
                try:
                    meme = await generate_meme(message.chat.id, message.bot)
                    await message.answer_photo(
                        photo=BufferedInputFile(meme, filename="meme.jpg")
                    )
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e):
                        await handle_rights(message, "automatic", "memes")
                except Exception as e:
                    logger.warning(f"Ошибка при автоматической генерации мема: {e!s}")
            elif choice == "polls":
                try:
                    await message.answer_poll(
                        question=await generate_sentence(message.chat.id),
                        options=await generate_sentences(
                            message.chat.id, random.randint(3, 6)
                        ),  # ty: ignore[invalid-argument-type]
                        explanation=await generate_sentence(message.chat.id),
                        is_anonymous=False,
                    )
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e):
                        await handle_rights(message, "automatic", "polls")
                except Exception as e:
                    logger.warning(f"Ошибка при автоматической генераwии опроса: {e!s}")
            elif choice == "reactions":
                try:
                    set_reactions = [
                        "❤",
                        "👍",
                        "👎",
                        "🔥",
                        "🥰",
                        "👏",
                        "😁",
                        "🤔",
                        "🤯",
                        "😱",
                        "🤬",
                        "😢",
                        "🎉",
                        "🤩",
                        "🤮",
                        "💩",
                        "🙏",
                        "👌",
                        "🕊",
                        "🤡",
                        "🥱",
                        "🥴",
                        "😍",
                        "🐳",
                        "❤‍🔥",
                        "🌚",
                        "🌭",
                        "💯",
                        "🤣",
                        "⚡",
                        "🍌",
                        "🏆",
                        "💔",
                        "🤨",
                        "😐",
                        "🍓",
                        "🍾",
                        "💋",
                        "🖕",
                        "😈",
                        "😴",
                        "😭",
                        "🤓",
                        "👻",
                        "👨‍💻",
                        "👀",
                        "🎃",
                        "🙈",
                        "😇",
                        "😨",
                        "🤝",
                        "✍",
                        "🤗",
                        "🫡",
                        "🎅",
                        "🎄",
                        "☃",
                        "💅",
                        "🤪",
                        "🗿",
                        "🆒",
                        "💘",
                        "🙉",
                        "🦄",
                        "😘",
                        "💊",
                        "🙊",
                        "😎",
                        "👾",
                        "🤷‍♂",
                        "🤷",
                        "🤷‍♀",
                        "😡",
                    ]
                    react = ReactionTypeEmoji(emoji=random.choice(set_reactions))
                    await message.react([react])
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e):
                        await handle_rights(message, "automatic", "reactions")
                except Exception as e:
                    logger.warning(
                        f"Ошибка при автоматическом проставлении реакции: {e!s}"
                    )
            elif choice == "stickers":
                try:
                    sticker = random.choice(await read_stickers(message.chat.id))
                    await message.answer_sticker(sticker=sticker)
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e.message):
                        await handle_rights(message, "automatic", "stickers")
                    else:
                        await delete_sticker(sticker, message.chat.id)
                except Exception as e:
                    logger.warning(
                        f"Ошибка при автоматической генерации стикера: {e!s}"
                    )
            elif choice == "animations":
                try:
                    animation = random.choice(await read_animations(message.chat.id))
                    await message.answer_animation(animation=animation)
                except TelegramBadRequest as e:
                    if "not enough rights" in str(e.message):
                        await handle_rights(message, "automatic", "animations")
                    else:
                        await delete_animation(animation, message.chat.id)
                except Exception as e:
                    logger.warning(f"Ошибка при автоматической генерации гифки: {e!s}")

        if (
            message.text is not None
            and not re.findall(link_pattern, message.text)
            and not re.findall(commands_pattern, message.text)
        ):
            await write_words(message.text, message.chat.id)
        elif message.photo:
            await write_images(message.chat.id, message.photo[-1].file_id)
            if message.caption == "h j d":
                image = await message.bot.download(file=message.photo[-1].file_id)
                if image == None:
                    await message.reply(
                        "<tg-emoji emoji-id='5197389312718575425'>😪</tg-emoji> Не могу найти изображение, чтобы сгенерировать Топо"
                    )
                else:
                    await message.bot.send_chat_action(
                        chat_id=message.chat.id, action="upload_photo"
                    )
                    demotivator = await generate_demotivator(message.chat.id, image)
                    await message.reply_photo(
                        photo=BufferedInputFile(demotivator, filename="demotivator.jpg")
                    )
            elif message.caption == "h j t":
                image = await message.bot.download(file=message.photo[-1].file_id)
                if image == None:
                    await message.reply(
                        "<tg-emoji emoji-id='5197389312718575425'>😪</tg-emoji> Не могу найти изображение, чтобы сгенерировать Топо"
                    )
                else:
                    await message.bot.send_chat_action(
                        chat_id=message.chat.id, action="upload_photo"
                    )
                    topor = await generate_topor(message.chat.id, image)
                    await message.reply_photo(
                        photo=BufferedInputFile(topor[1], filename="topor.jpg"),
                        caption=topor[0],
                    )

        if (
            message.caption is not None
            and not re.findall(link_pattern, message.caption)
            and not re.findall(commands_pattern, message.caption)
        ):
            await write_words(message.caption, message.chat.id)
        if message.sticker is not None:
            await write_stickers(message.chat.id, message.sticker.file_id)
        if message.animation is not None:
            await write_animations(message.chat.id, message.animation.file_id)
    else:
        return
