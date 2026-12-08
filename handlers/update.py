"""стой не смотри Ш
ооооооохх бляяя
можешь смотреть я застрял
wow"""

import difflib
import logging
import os
import shutil

import aiofiles
from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError
from aiogram.types import LinkPreviewOptions
from pkld import pkld

from database.requests import delete_group

logger = logging.getLogger(__name__)


@pkld
def last_file():
    return open("CHANGELOG.md", "rt").readlines()


async def get_changes() -> str:
    async with aiofiles.open("CHANGELOG.md", encoding="utf-8") as f:
        new_file = await f.readlines()

        d = difflib.Differ()
        diffs = d.compare(last_file(), new_file)

        s = ""

        for line in diffs:
            code = line[:2]
            if code == "+ ":
                s += line[2:].strip() + "\n"

        last_file.clear()
        last_file()

        return s.replace("\\n", "\n")


async def update_broadcast(bot: Bot) -> None:
    changes = await get_changes()
    if changes != "":
        chats = [
            int(n)
            for n in os.listdir("chats")
            if os.path.isdir(os.path.join("chats", n))
        ]
        for chat_id in chats:
            try:
                await bot.send_message(
                    chat_id,
                    text="<b>Бот обновился! <tg-emoji emoji-id='5197442707751996058'>🆗</tg-emoji></b>\nВот, что нового было добавлено или исправлено:\n\n"
                    + changes
                    + """\n<i>Если вы видите это сообщение, то в вашем чате находится инстанс сообщества. Узнайте <a href="https://t.me/openglypa/7">больше</a> об этом и <a href="https://github.com/ugliestie/openglypa">поднимите свой</a>, чтобы ни от кого не зависеть.</i>""",
                    link_preview_options=LinkPreviewOptions(is_disabled=True),
                )
            except TelegramForbiddenError as e:
                if "the group chat was deleted" in str(e):
                    shutil.rmtree(f"chats/{chat_id}")
                    await delete_group(chat_id)
                else:
                    logger.error(
                        f"Ошибка при апдейтном сообщении в чате {chat_id}: {e!s}"
                    )
            except TelegramBadRequest as e:
                if "chat not found" in str(e):
                    shutil.rmtree(f"chats/{chat_id}")
                    await delete_group(chat_id)
                else:
                    logger.error(
                        f"Ошибка при апдейтном сообщении в чате {chat_id}: {e!s}"
                    )
            except Exception as e:
                logger.error(f"Ошибка при апдейтном сообщении в чате {chat_id}: {e!s}")
