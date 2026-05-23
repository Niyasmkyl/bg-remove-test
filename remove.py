from rembg import remove
from PIL import Image

input_image = Image.open("photo.png")

output_image = remove(
    input_image,
    alpha_matting=True
)

output_image.save("output.png", optimize=True)
print("removed background!")