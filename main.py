import argparse
from pathlib import Path

from rembg import remove
from PIL import Image


def main():
    parser = argparse.ArgumentParser(description="Remove an image background.")
    parser.add_argument("input", nargs="?", type=Path, default=Path("weeknd.webp"))
    parser.add_argument("output", nargs="?", type=Path, default=Path("output.png"))
    args = parser.parse_args()

    if args.input.resolve() == args.output.resolve():
        parser.error("Input and output must be different files.")
    try:
        with Image.open(args.input) as image:
            output = remove(image)
            output.save(args.output)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Could not process image: {exc}\n")


if __name__ == "__main__":
    main()
