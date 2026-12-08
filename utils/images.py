import math
import random
import textwrap
from io import BytesIO

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

from utils.chat_data import *
from utils.telethon_methods import (
    get_chat_members_images,
    get_chat_members_names,
    get_chat_profile_picture,
)
from utils.text import generate_sentence, generate_sentences, generate_word


# Для демотиваторов использовался код библиотеки simpledemotivators
# https://github.com/Infqq/simpledemotivators/blob/main/simpledemotivators/Demotivator.py
async def generate_demotivator(chat_id: int, image: BinaryIO) -> bytes:
    """Генерация демотиватора

    Args:
        chat_id (int): id группового чата
        image (bytes): изображение, которое будет в демотиваторе

    Returns:
        bytes: готовый демотиватор
    """

    user_img = Image.open(image).convert("RGBA")
    user_img = ImageOps.cover(user_img, (1050, 710))
    user_img = ImageOps.expand(user_img, border=10, fill="#000000")
    user_img = ImageOps.expand(user_img, border=2, fill="#ffffff")

    (width_u, height_u) = user_img.size

    img = Image.new("RGB", (width_u + 220, height_u + 318), color="black")

    (width, height) = img.size
    center_x, center_y = (width / 2), (height / 2)

    user_img_x = center_x - (width_u / 2)
    user_img_y = center_y - (height_u / 2)

    img.paste(
        user_img, (int(user_img_x), int(user_img_y - ((height - height_u) / 2 - 110)))
    )

    drawer = ImageDraw.Draw(img)

    font_name = "./utils/resources/fonts/timesnewroman.ttf"
    top_size = 80
    bottom_size = 60

    text = await generate_sentences(chat_id=chat_id, count=2, size=3)

    font_1 = ImageFont.truetype(font=font_name, size=top_size, encoding="UTF-8")
    text_width = font_1.getlength(text[0])

    while text_width >= width_u:
        font_1 = ImageFont.truetype(font=font_name, size=top_size, encoding="UTF-8")
        text_width = font_1.getlength(text[0])
        top_size -= 1

    font_2 = ImageFont.truetype(font=font_name, size=bottom_size, encoding="UTF-8")
    text_width = font_2.getlength(text[1])

    if top_size != 80:
        bottom_size = top_size - 30

    while text_width >= width_u:
        font_2 = ImageFont.truetype(font=font_name, size=bottom_size, encoding="UTF-8")
        text_width = font_2.getlength(text[1])
        bottom_size -= 1

    size_1 = drawer.textlength(text[0], font=font_1)
    size_2 = drawer.textlength(text[1], font=font_2)

    drawer.text(
        ((width - size_1) / 2, height_u + 125), text[0], fill="white", font=font_1
    )
    drawer.text(
        ((width - size_2) / 2, height_u + 125 + top_size + 10),
        text[1],
        fill="white",
        font=font_2,
    )

    byte_io = BytesIO()
    byte_io.name = "image.jpg"

    img.save(byte_io, "JPEG")
    byte_io.seek(0)

    return byte_io.read()


async def generate_meme(chat_id: int, bot: Bot) -> bytes:  # ty: ignore[invalid-implicit-return]
    """Генерация мема

    Args:
        chat_id (int): id группового чата

    Returns:
        bytes: готовый мем
    """
    select = random.randint(1, 40)

    if select == 1:
        img = Image.open("./utils/resources/templates/1.jpg")
        text = await generate_sentence(chat_id=chat_id)

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 25, encoding="UTF-8"
        )
        image_width, _image_height = img.size

        y_text = 750
        lines = textwrap.wrap(text, width=11)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 35, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 2:
        img = Image.open("./utils/resources/templates/2.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((639, 348))
        )

        img.paste(img_paste)

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 3:
        img = Image.open("./utils/resources/templates/3.jpg")
        text = await generate_sentences(chat_id=chat_id, count=3)

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 35, encoding="UTF-8"
        )
        image_width = 595

        y_text = 205
        lines = textwrap.wrap(text[0], width=33)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 430
        lines = textwrap.wrap(text[1], width=20)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 125, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        lines = textwrap.wrap(text[2], width=28)
        if len(lines) != 1:
            y_text = 685
        else:
            y_text = 713
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 4:
        img = Image.open("./utils/resources/templates/4.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((1000, 538))
        )

        img.paste(img_paste, (0, 460))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 5:
        img = Image.open("./utils/resources/templates/5.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((426, 299))
        )

        img.paste(img_paste, (520, 105))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 6:
        img = Image.open("./utils/resources/templates/6.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 15, encoding="UTF-8"
        )
        image_width, _image_height = img.size
        text = await generate_sentence(chat_id=chat_id)

        y_text = 340
        lines = textwrap.wrap(text, width=20)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 5, y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 7:
        img = Image.open("./utils/resources/templates/7.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 35, encoding="UTF-8"
        )
        image_width, _image_height = img.size
        text = await generate_sentence(chat_id=chat_id)

        y_text = 10
        lines = textwrap.wrap(text, width=20)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 8:
        img = Image.open("./utils/resources/templates/8.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 32, encoding="UTF-8"
        )
        image_width, _image_height = img.size
        text = await generate_sentences(chat_id=chat_id, count=3)

        y_text = 305
        lines = textwrap.wrap(text[0], width=13)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 190, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 170
        lines = textwrap.wrap(text[1], width=19)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 90, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 520
        lines = textwrap.wrap(text[2], width=13)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 190, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 9:
        img = Image.open("./utils/resources/templates/9.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 20, encoding="UTF-8"
        )
        image_width, _image_height = img.size
        text = await generate_sentences(chat_id=chat_id, count=2)

        y_text = 32
        lines = textwrap.wrap(text[0], width=10)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 165, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 49
        lines = textwrap.wrap(text[1], width=10)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 190, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 10:
        img = Image.open("./utils/resources/templates/10.png")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 50, encoding="UTF-8"
        )
        image_width = img.size[0]
        text = await generate_sentences(chat_id=chat_id, count=2)

        y_text = 178
        lines = textwrap.wrap(text[0], width=20)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        y_text = 1156
        lines = textwrap.wrap(text[1], width=20)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 11:
        img = Image.open("./utils/resources/templates/11.png")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 30, encoding="UTF-8"
        )
        image_width = img.size[0]
        text = await generate_sentences(chat_id=chat_id, count=4)

        y_text = 250
        lines = textwrap.wrap(text[0], width=15)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 180, y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        y_text = 250
        lines = textwrap.wrap(text[1], width=15)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 570, y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        y_text = 730
        lines = textwrap.wrap(text[2], width=15)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 180, y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        y_text = 730
        lines = textwrap.wrap(text[3], width=15)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 570, y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 12:
        img = Image.open("./utils/resources/templates/12.jpg").convert("RGBA")

        pfp = await get_chat_profile_picture(chat_id=chat_id)

        if pfp is None:
            img_paste_0 = (
                (await profile_photo_fallback(chat_id, bot))
                .convert("RGBA")
                .resize((107, 107))
            )
        else:
            img_paste_0 = Image.open(pfp).convert("RGBA").resize((107, 107))
        img.paste(circlefy(img_paste_0), (210, 6))

        img_paste_1 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_1, (30, 134))

        img_paste_2 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_2, (235, 134))

        img_paste_3 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_3, (438, 134))

        img_paste_4 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_4, (30, 362))

        img_paste_5 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_5, (235, 362))

        img_paste_6 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_6, (438, 362))

        img_paste_7 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_7, (30, 579))

        img_paste_8 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_8, (235, 579))

        img_paste_9 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((189, 132))
        )
        img.paste(img_paste_9, (438, 579))

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 13:
        img = Image.open("./utils/resources/templates/13.jpg")

        drawer = ImageDraw.Draw(img)
        text = await generate_sentence(chat_id=chat_id)

        fontsize = 50

        font = ImageFont.truetype("./utils/resources/fonts/impact.ttf", fontsize)
        while (
            font.getbbox(text)[3] - font.getbbox(text)[1] > 105
            or font.getlength(text) > 980
        ):
            fontsize -= 1
            font = ImageFont.truetype("./utils/resources/fonts/impact.ttf", fontsize)

        fontsize -= 1
        font = ImageFont.truetype("./utils/resources/fonts/impact.ttf", fontsize)

        drawer.text((500, 55), text, fill="black", font=font, anchor="mm")

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 14:
        img = Image.open("./utils/resources/templates/14.png")

        drawer = ImageDraw.Draw(img)
        text = await generate_sentence(chat_id=chat_id, size=1)

        fontsize = 20

        font = ImageFont.truetype("./utils/resources/fonts/impact.ttf", fontsize)
        while font.getlength(text) > 160:
            fontsize -= 1
            font = ImageFont.truetype("./utils/resources/fonts/impact.ttf", fontsize)

        fontsize -= 1
        font = ImageFont.truetype("./utils/resources/fonts/impact.ttf", fontsize)

        drawer.text((330, 70), text, fill="black", font=font, anchor="mm")

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 15:
        img = Image.open("./utils/resources/templates/15.png")

        img_paste_1 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((411, 259))
        )
        img.paste(img_paste_1, (74, 34))

        img_paste_2 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((277, 223))
        )
        img.paste(img_paste_2, (501, 744))

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 16:
        img = Image.open("./utils/resources/templates/16.png")
        img_0 = Image.open("./utils/resources/templates/16.png")
        img_paste_1 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((581, 539))
        )
        img.paste(img_paste_1, (594, 6))
        img.paste(img_0, mask=img_0)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 17:
        img = Image.open("./utils/resources/templates/17.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((355, 355))
        )

        img.paste(img_paste, (-81, 201))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 18:
        img = Image.open("./utils/resources/templates/18.png")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 50, encoding="UTF-8"
        )
        image_width = img.size[0]
        text = await generate_sentence(chat_id=chat_id, size=2)

        y_text = 320
        lines = textwrap.wrap(text, width=20)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 25, y_text),
                line,
                fill="black",
                font=font,
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 19:
        img = Image.open("./utils/resources/templates/19.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 45, encoding="UTF-8"
        )
        image_width = img.size[0]
        text = await generate_sentences(chat_id=chat_id, count=2)

        y_text = 120
        lines = textwrap.wrap(text[0], width=20)

        if len(lines) > 1:
            y_text -= (50 * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                stroke_width=2,
                stroke_fill="black",
                font=font,
            )
            y_text += line_height

        y_text = 565
        lines = textwrap.wrap(text[1], width=25)

        if len(lines) > 1:
            y_text -= (50 * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                stroke_width=2,
                stroke_fill="black",
                font=font,
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 20:
        img = Image.open("./utils/resources/templates/20.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 40, encoding="UTF-8"
        )
        image_width = img.size[0]
        text = await generate_sentence(chat_id=chat_id)

        y_text = 230
        lines = textwrap.wrap(text, width=25)

        if len(lines) > 1:
            y_text -= (font.size * (len(lines) - 1)) // 2

        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 135, y_text),
                line,
                fill="white",
                stroke_width=2,
                stroke_fill="black",
                font=font,
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 21:
        img = Image.open("./utils/resources/templates/21.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 45, encoding="UTF-8"
        )
        image_width, _image_height = img.size
        text = await generate_sentences(chat_id=chat_id, count=2)

        y_text = 4
        lines = textwrap.wrap(text[0], width=30)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[2]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 440
        lines = textwrap.wrap(text[1], width=20)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[2]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 22:
        img = Image.open("./utils/resources/templates/22.jpg")

        drawer = ImageDraw.Draw(img)
        font = ImageFont.truetype(
            "./utils/resources/fonts/timesnewroman.ttf", 35, encoding="UTF-8"
        )
        font_title = ImageFont.truetype(
            "./utils/resources/fonts/impact.ttf", 60, encoding="UTF-8"
        )
        image_width, _image_height = img.size
        text = await generate_sentences(chat_id=chat_id, count=7, size=2)

        y_text = 8
        lines = textwrap.wrap(text[0] + "?", width=30)
        for line in lines:
            line_width = font_title.getbbox(line)[2]
            line_height = font_title.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="black",
                font=font_title,
            )
            y_text += line_height

        y_text = 122
        lines = textwrap.wrap(text[1], width=15)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 235, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 122
        lines = textwrap.wrap(text[2], width=15)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 122
        lines = textwrap.wrap(text[3], width=15)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 245, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 438
        lines = textwrap.wrap(text[4], width=15)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) - 230, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 438
        lines = textwrap.wrap(text[5], width=15)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2), y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        y_text = 438
        lines = textwrap.wrap(text[6], width=15)
        for line in lines:
            line_width = font.getbbox(line)[2]
            line_height = font.getbbox(line)[3]
            drawer.text(
                (((image_width - line_width) / 2) + 245, y_text),
                line,
                fill="white",
                font=font,
                stroke_width=2,
                stroke_fill="black",
            )
            y_text += line_height

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 23:
        img = Image.new("RGB", (735, 717), color="white")
        img_template = Image.open("./utils/resources/templates/23.png").convert("RGBA")
        img_paste_1 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((365, 365))
        )
        img_paste_2 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((365, 365))
        )
        img_paste_3 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((365, 365))
        )
        img_paste_4 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((365, 365))
        )

        img.paste(img_paste_1, (0, 0))
        img.paste(img_paste_2, (370, 0))
        img.paste(img_paste_3, (0, 370))
        img.paste(img_paste_4, (370, 370))
        img.paste(img_template, (0, 0), img_template)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 24:
        img = Image.open("./utils/resources/templates/24.jpg")
        image_width, image_height = img.size
        aspect_ratio = image_height / image_width
        new_h = 436
        new_w = int(new_h * aspect_ratio)
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((new_w, new_h))
        )

        img.paste(img_paste, (int(-(new_w - image_width) / 2), 0))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        img.show()
        byte_io.seek(0)

        return byte_io.read()

    if select == 25:
        img = Image.open("./utils/resources/templates/25.png")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((472, 349))
        )

        img.paste(img_paste, (9, 208))

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 26:
        img = Image.open("./utils/resources/templates/26.png")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((712, 511))
        )

        img.paste(img_paste, (30, 271))

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 27:
        img = Image.new("RGBA", (481, 485), color="black")
        temp = Image.open("./utils/resources/templates/27.png").convert("RGBA")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((473, 247))
        )

        img.paste(img_paste, (2, 115))
        img.paste(temp, mask=temp)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 28:
        img = Image.open("./utils/resources/templates/28.png")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((260, 171))
        )

        img.paste(img_paste, (243, 316))

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 29:
        img = Image.open("./utils/resources/templates/29.jpg").convert("RGBA")

        imgs = await get_chat_members_images(chat_id, 2)

        img_paste_1 = Image.open(imgs[0]).convert("RGBA").resize((470, 470))

        img_paste_2 = Image.open(imgs[1]).convert("RGBA").resize((470, 470))

        img.paste(circlefy(img_paste_1), (98, 530), mask=img_paste_1)
        img.paste(circlefy(img_paste_2), (651, 530), mask=img_paste_2)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 30:
        img = Image.open("./utils/resources/templates/30.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((736, 437))
        )

        img.paste(img_paste, (0, 111))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 31:
        img = Image.open("./utils/resources/templates/31.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((736, 396))
        )

        img.paste(img_paste, (0, 0))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 32:
        img = Image.open("./utils/resources/templates/32.jpg").convert("RGBA")

        imgs = await get_chat_members_images(chat_id, 2)

        img_paste_1 = Image.open(imgs[0]).convert("RGBA").resize((118, 118))

        img_paste_2 = Image.open(imgs[1]).convert("RGBA").resize((118, 118))

        img.paste(circlefy(img_paste_1), (28, 105), mask=img_paste_1)
        img.paste(circlefy(img_paste_2), (26, 353), mask=img_paste_2)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 33:
        img = Image.open("./utils/resources/templates/33.jpg").convert("RGBA")

        imgs = await get_chat_members_images(chat_id, 3)

        img_paste_1 = Image.open(imgs[0]).convert("RGBA").resize((169, 169))

        img_paste_2 = Image.open(imgs[1]).convert("RGBA").resize((169, 169))

        img_paste_3 = Image.open(imgs[2]).convert("RGBA").resize((169, 169))

        img.paste(circlefy(img_paste_1), (54, 232), mask=img_paste_1)
        img.paste(circlefy(img_paste_2), (280, 232), mask=img_paste_2)
        img.paste(circlefy(img_paste_3), (509, 232), mask=img_paste_3)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 34:
        img = Image.open("./utils/resources/templates/34.jpg")

        imgs = await get_chat_members_images(chat_id, 1)

        img_paste = Image.open(imgs[0]).resize((383, 525))

        img.paste(img_paste)

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 35:
        img = Image.open("./utils/resources/templates/35.jpg")
        img_paste = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((1100, 786))
        )

        img.paste(img_paste, (0, 294))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 36:
        img = Image.open("./utils/resources/templates/36.jpg")
        img_paste_1 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((490, 286))
        )
        img_paste_2 = (
            Image.open(await random_image(chat_id=chat_id, bot=bot))
            .convert("RGBA")
            .resize((490, 286))
        )

        img.paste(img_paste_1, (92, 320))
        img.paste(img_paste_2, (665, 320))

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 37:
        img = Image.open("./utils/resources/templates/37.jpg")

        drawer = ImageDraw.Draw(img)
        image_width = img.size[0]
        text = (
            "Nooo don't kill yourself your so " + await generate_word(chat_id) + " aha"
        )

        img_fraction = 0.9
        fontsize = 1

        font = ImageFont.truetype("./utils/resources/fonts/nimbus.ttf", fontsize)
        while font.getlength(text) < img_fraction * image_width:
            fontsize += 1
            font = ImageFont.truetype("./utils/resources/fonts/nimbus.ttf", fontsize)

        fontsize -= 1
        font = ImageFont.truetype("./utils/resources/fonts/nimbus.ttf", fontsize)

        y_text = 632
        line_width = font.getbbox(text)[2]
        drawer.text(
            (((image_width - line_width) / 2), y_text), text, fill="white", font=font
        )

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 38:
        img = Image.open("./utils/resources/templates/38.png").convert("RGBA")

        imgs = await get_chat_members_images(chat_id, 7)

        img_paste_1 = Image.open(imgs[0]).convert("RGBA").resize((94, 94))

        img_paste_2 = Image.open(imgs[1]).convert("RGBA").resize((94, 94))

        img_paste_3 = Image.open(imgs[2]).convert("RGBA").resize((94, 94))

        img_paste_4 = Image.open(imgs[3]).convert("RGBA").resize((94, 94))

        img_paste_5 = Image.open(imgs[4]).convert("RGBA").resize((94, 94))

        img_paste_6 = Image.open(imgs[5]).convert("RGBA").resize((94, 94))

        img_paste_7 = Image.open(imgs[6]).convert("RGBA").resize((94, 94))

        img.paste(circlefy(img_paste_1), (24, 11), mask=img_paste_1)
        img.paste(circlefy(img_paste_2), (24, 128), mask=img_paste_2)
        img.paste(circlefy(img_paste_3), (24, 244), mask=img_paste_3)
        img.paste(circlefy(img_paste_4), (24, 360), mask=img_paste_4)
        img.paste(circlefy(img_paste_5), (24, 476), mask=img_paste_5)
        img.paste(circlefy(img_paste_6), (24, 592), mask=img_paste_6)
        img.paste(circlefy(img_paste_7), (24, 708), mask=img_paste_7)

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 39:
        img = Image.open("./utils/resources/templates/39.jpg").convert("RGBA")

        pfp = await get_chat_profile_picture(chat_id=chat_id)

        if pfp is None:
            img_paste_0 = (
                (await profile_photo_fallback(chat_id, bot))
                .convert("RGBA")
                .resize((107, 107))
            )
        else:
            img_paste_0 = Image.open(pfp).convert("RGBA").resize((107, 107))
        img.paste(circlefy(img_paste_0), (210, 6))

        imgs = await get_chat_members_images(chat_id, 8)

        img_paste_1 = Image.open(imgs[0]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_1), (25, 116))

        img_paste_2 = Image.open(imgs[1]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_2), (201, 116))

        img_paste_3 = Image.open(imgs[2]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_3), (385, 116))

        img_paste_4 = Image.open(imgs[3]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_4), (575, 116))

        img_paste_5 = Image.open(imgs[4]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_5), (25, 312))

        img_paste_6 = Image.open(imgs[5]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_6), (201, 312))

        img_paste_7 = Image.open(imgs[6]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_7), (385, 312))

        img_paste_8 = Image.open(imgs[7]).convert("RGBA").resize((97, 97))
        img.paste(circlefy(img_paste_8), (575, 312))

        byte_io = BytesIO()
        byte_io.name = "image.png"

        img.save(byte_io, "PNG")
        byte_io.seek(0)

        return byte_io.read()

    if select == 40:
        img = Image.open("./utils/resources/templates/40.jpg")
        user = (await get_chat_members_names(chat_id, 1))[0]

        font = ImageFont.truetype(
            "./utils/resources/fonts/roboto.ttf", 22, encoding="UTF-8"
        )

        text_size = font.getbbox(user)
        bubble = Image.new("RGBA", (int(text_size[2] + 50), int(text_size[3] + 50)))
        drawer = ImageDraw.Draw(bubble)
        drawer.rounded_rectangle(
            ((0, 0), (int(text_size[2] + 50), int(text_size[3] + 50))),
            int((text_size[3] + 50) / 2),
            fill="#262626",
        )

        (W, H) = bubble.size

        drawer.text((W / 2, H / 2), user, fill="white", font=font, anchor="mm")

        img.paste(bubble, (100, 661), bubble)

        byte_io = BytesIO()
        byte_io.name = "image.jpg"

        img.save(byte_io, "JPEG")
        byte_io.seek(0)

        return byte_io.read()


async def profile_photo_fallback(chat_id: int, bot: Bot) -> Image.Image:
    """Сгенерировать аватарку для чата, у которого нет собственной

    Args:
        chat_id (int): id чата
        bot (Bot): инстанс бота

    Returns:
        Image.Image: аватарка из фона и первых букв первых двух слов чата
    """
    letters = [
        sample[0].upper()
        for sample in (await bot.get_chat(chat_id)).title.split()[:2]  # ty: ignore[missing-union-attribute]
    ]
    title = "".join(letters)

    W, H = (300, 300)

    font = ImageFont.truetype(
        font="./utils/resources/fonts/roboto.ttf", size=120, encoding="UTF-8"
    )

    im = Image.new("RGBA", (W, H), "#ee9eb3")
    draw = ImageDraw.Draw(im)
    draw.text((W / 2, H / 2), title, font=font, anchor="mm")
    return im


def circlefy(image: Image.Image) -> Image.Image:
    """Обрезать изображение в круг с прозрачным фоном

    Args:
        image (Image.Image): изображение

    Returns:
        Image.Image: обрезанное изображение
    """
    (width, _height) = image.size

    mask = Image.new(mode="L", size=(width, width), color=0)
    draw = ImageDraw.Draw(mask)
    draw.circle(xy=(width / 2, width / 2), radius=width / 2, fill=255)
    image.putalpha(mask)
    return image


async def generate_drown(image: BinaryIO) -> bytes:
    """Утопить изображение

    Args:
        image (BinaryIO): изображение

    Returns:
        bytes: утопленное изображением
    """

    im = Image.open(image)
    image_width, image_height = im.size

    drown = ImageOps.fit(
        Image.open("./utils/resources/templates/drown.png"), (image_width, image_height)
    )

    # Искривление адаптировано с
    # https://github.com/noelleleigh/glitch_me/blob/master/glitch_me/effects.py

    for ypos in range(im.size[1]):
        box = (0, ypos, im.size[0], ypos + 1)
        line = im.crop(box)
        offset = int(25 * math.sin(2 * math.pi * (ypos / im.size[1])))
        line = ImageChops.offset(line, offset, 0)
        im.paste(line, box=box)

    im.paste(drown, drown)

    byte_io = BytesIO()
    byte_io.name = "image.png"

    im.save(byte_io, "PNG")
    byte_io.seek(0)

    return byte_io.read()
