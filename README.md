# Simple Background Remover

A simple Python project that removes the background from an image using **`rembg`** in just **5 lines of code**.

## Features

* Automatic background removal
* Uses the `rembg` library
* Minimal Python code
* Outputs the image with a transparent background

## Requirements

* Python 3.8+
* `rembg`
* Pillow

## Installation

```bash
pip install rembg pillow
```

## Usage

Place your input image in the project folder and run:

```python
from rembg import remove
from PIL import Image

input_image = Image.open("input.jpg")
output_image = remove(input_image)
output_image.save("output.png")
```

That's it — **5 lines of actual processing code** to remove the background.

## Example

```text
Input Image
     ↓
   rembg
     ↓
Transparent PNG
```

The output image is saved as a **PNG** so that the removed background can remain transparent.

## Tech Stack

| Technology | Purpose            |
| ---------- | ------------------ |
| Python     | Programming        |
| rembg      | Background removal |
| Pillow     | Image processing   |

## Project Structure

```text
Background-Removal/
│
├── input.jpg
├── output.png
├── main.py
└── README.md
```

## Learning Purpose

This project was created as a small hands-on experiment to understand how pre-trained AI models can be used for **image processing and background removal** with minimal code.

---

**Simple AI project using Python + rembg.**
