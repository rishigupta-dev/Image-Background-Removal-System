"""Command-line demo for Member 4's solid background feature."""

import argparse
from background_customization import apply_solid_background


def main():
    parser = argparse.ArgumentParser(
        description="Put a transparent PNG subject on a solid background colour."
    )
    parser.add_argument("input_png", help="Path to Rishi's transparent PNG")
    parser.add_argument("output_png", help="A new output path ending in .png")
    parser.add_argument(
        "colour",
        help='Background colour, e.g. "white", "lightblue", or "#ADD8E6"',
    )
    args = parser.parse_args()

    try:
        saved_path = apply_solid_background(
            args.input_png, args.output_png, args.colour
        )
    except (FileNotFoundError, ValueError, OSError) as error:
        parser.error(str(error))

    print(f"Success! Background image saved to: {saved_path}")


if __name__ == "__main__":
    main()
