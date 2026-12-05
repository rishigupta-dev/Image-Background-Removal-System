
from PIL import Image, ImageColor

def change_background_color(image, color):
    """
    Change the background colour of a transparent image.
    """
    image = image.convert("RGBA")

    background_color = ImageColor.getrgb(color)

    background = Image.new(
        "RGBA",
        image.size,
        background_color + (255,)
    )

    result = Image.alpha_composite(background, image)

    return result.convert("RGB")
