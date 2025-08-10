"""
Simple program that converts left quarter of an image to black color
Istalled Pillow and used Image module
"""
from PIL import Image
# using open() method to save image
img = Image.open("accent.jpg")

# used new() method to create a black image with dimension equal to that of left quarter
black = Image.new("RGB", size=(450, 600), color=(0, 0, 0))

# pasted the black image in the left quarter of original image
img.paste(black, (0, 0, 450, 600))

img.save("Convert.jpg")
