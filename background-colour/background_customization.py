"""
Reusable solid-background replacement for transparent PNG images.
Requires Pillow: python -m pip install Pillow
"""

from pathlib import Path
from PIL import Image, ImageColor


def apply_solid_background(input_png, output_png, colour):
    """
    Place a transparent PNG subject over a solid colour.

    Args:
        input_png: Path to Rishi's transparent PNG.
        output_png: A different path where the finished PNG will be saved.
        colour: Pillow colour name (for example, "white", "lightblue")
                or a hex value (for example, "#ADD8E6").

    Returns:
        The output path as a string.

    The original input is never overwritten. Image dimensions and the
    subject's alpha/soft edges are preserved.
    """
    input_path = Path(input_png).expanduser().resolve()
    output_path = Path(output_png).expanduser().resolve()

    if not input_path.is_file():
        raise FileNotFoundError(f"Input PNG was not found: {input_path}")
    if input_path == output_path:
        raise ValueError("Input and output paths must be different. The original PNG is protected.")
    if input_path.suffix.lower() != ".png":
        raise ValueError("The input file must be a PNG.")
    if output_path.suffix.lower() != ".png":
        raise ValueError("Please use a .png extension for the output file.")

    try:
        background_colour = ImageColor.getcolor(colour, "RGBA")
    except (ValueError, TypeError) as exc:
        raise ValueError(
            f"Unknown colour '{colour}'. Try 'white', 'lightblue', or '#ADD8E6'."
        ) from exc

    with Image.open(input_path) as opened_image:
        if opened_image.format != "PNG":
            raise ValueError("The input file must be a PNG image.")

        # Convert also handles palette PNGs that store transparency in metadata.
        subject = opened_image.convert("RGBA")

        # Require actual transparency so an ordinary opaque image is not
        # mistakenly presented as a background-removed subject.
        alpha = subject.getchannel("A")
        if alpha.getextrema() == (255, 255):
            raise ValueError(
                "This PNG has no transparent pixels. Use the transparent PNG "
                "exported by the background-removal step."
            )

        background = Image.new("RGBA", subject.size, background_colour)
        # Alpha compositing keeps semi-transparent edge pixels smooth.
        result = Image.alpha_composite(background, subject)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        result.save(output_path, format="PNG")

    return str(output_path)
