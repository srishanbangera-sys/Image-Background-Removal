from rembg import remove
from PIL import Image

input = Image.open("weeknd.webp")

output = remove(input)

output.save("output.png")