import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile


def save_image(output, destination):
    """Encode to a sibling temp file before replacing the destination."""
    with NamedTemporaryFile(
        dir=destination.parent, suffix=destination.suffix, delete=False
    ) as temp_file:
        temp_path = Path(temp_file.name)
    try:
        output.save(temp_path)
        temp_path.replace(destination)
    finally:
        temp_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description="Remove an image background.")
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).resolve().with_name("weeknd.webp"))
    parser.add_argument("output", nargs="?", type=Path, default=Path("output.png"))
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Input path does not exist or is not an image file: {args.input}")

    destination = args.output.resolve()
    if not destination.parent.is_dir():
        parser.error(f"Output directory does not exist or is not a directory: {destination.parent}")

    if destination.is_dir():
        parser.error(f"Output path is a directory, not an image file: {destination}")

    same_file = args.input.resolve() == args.output.resolve()
    if not same_file:
        try:
            same_file = args.input.samefile(args.output)
        except FileNotFoundError:
            pass  # A new output file is allowed.
        except OSError as exc:
            parser.exit(1, f"Could not compare input and output paths: {exc}\n")
    if same_file:
        parser.error("Input and output must be different files.")
    try:
        from rembg import remove
        from PIL import Image, ImageOps
    except ImportError as exc:
        parser.exit(1, f"Could not load the image-processing dependencies: {exc}\n")

    image_format = Image.registered_extensions().get(destination.suffix.lower())
    if image_format not in Image.SAVE:
        parser.error("Output must have a supported image extension (for example, .png).")

    try:
        with Image.open(args.input) as image:
            output = remove(ImageOps.exif_transpose(image))
            save_image(output, destination)
    except Image.DecompressionBombError:
        parser.exit(1, "The image is too large to process safely. Try a smaller image.\n")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Could not process image: {exc}\n")


if __name__ == "__main__":
    main()
