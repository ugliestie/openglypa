import asyncio
import random
from io import BytesIO

from telethon.sync import TelegramClient

from utils.config import API_HASH, API_ID, TOKEN

client = TelegramClient("session_name", API_ID, API_HASH)


async def get_chat_members_images(chat_id: int, count: int) -> list[BytesIO]:
    await client.start(bot_token=TOKEN)  # ty: ignore[invalid-await]
    async with client:
        chat_members = []
        async for member in client.iter_participants(chat_id):
            if member.bot is False and member.photo is not None:
                chat_members.append(member.id)
        if len(chat_members) > count:
            choices = random.sample(chat_members, k=count)
        else:
            choices = random.choices(chat_members, k=count)
        images = []
        for user_id in choices:
            images.append(
                BytesIO(
                    await client.download_profile_photo(
                        user_id,
                        download_big=False,
                        file=bytes,  # ty: ignore[invalid-argument-type]
                    )  # ty: ignore[invalid-argument-type]
                )
            )
        await client.disconnect()
        return images


async def get_chat_members_names(chat_id: int, count: int) -> list[str]:
    await client.start(bot_token=TOKEN)  # ty: ignore[invalid-await]
    async with client:
        chat_members = []
        async for member in client.iter_participants(chat_id):
            if member.bot is False:
                if member.last_name:
                    chat_members.append(f"{member.first_name} {member.last_name}")
                else:
                    chat_members.append(f"{member.first_name}")
        await client.disconnect()
        if len(chat_members) > count:
            choices = random.sample(chat_members, k=count)
        else:
            choices = random.choices(chat_members, k=count)
        return choices


async def get_chat_profile_picture(chat_id: int) -> BytesIO | None:
    await client.start(bot_token=TOKEN)  # ty: ignore[invalid-await]
    async with client:
        image = await client.download_profile_photo(
            chat_id,
            download_big=False,
            file=bytes,  # ty: ignore[invalid-argument-type]
        )
        if image is None:
            return None
        else:
            image = BytesIO(image)  # ty: ignore[invalid-argument-type]
        await client.disconnect()
        return image


if __name__ == "__main__":
    asyncio.run(get_chat_members_images(-1002297238614, 1))
