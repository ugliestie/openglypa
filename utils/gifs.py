from io import BytesIO
from typing import BinaryIO

from PIL import Image, ImageOps, ImageSequence


async def generate_nuke(image: BinaryIO) -> bytes:
    """Взорвать изображение

    Args:
        image (BinaryIO): изображение

    Returns:
        bytes: гифка со взорванным изображением
    """
    gif = Image.open("./utils/resources/gifs/nuke.gif")

    image_width, image_height = (457, 498)

    background = ImageOps.fit(Image.open(image), (image_width, image_height))
    background.show()

    frames = []
    for idx, frame in enumerate(ImageSequence.Iterator(gif)):
        frame = Image.new("RGBA", (image_width, image_height), color=(255, 0, 0, 0))
        frame.paste(background)
        frame.paste(
            ImageSequence.Iterator(gif)[idx],
            mask=ImageSequence.Iterator(gif)[idx].convert("RGBA"),
        )

        frames.append(frame)

    byte_io = BytesIO()
    byte_io.name = "nuke.gif"

    frames[0].save(
        byte_io,
        save_all=True,
        duration=50,
        append_images=frames[1:],
        loop=0,
        optimise=True,
        format="GIF",
    )
    byte_io.seek(0)

    return byte_io.read()
