#!/usr/bin/env python3
import argparse
from PIL import Image

ASCII_CHARS = "@%#*+=-:. "

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width / 1.65  # adjust for character aspect ratio
    new_height = int(new_width * ratio)
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    chars = [ASCII_CHARS[pixel * len(ASCII_CHARS) // 256] for pixel in pixels]
    return "".join(chars)

def get_color(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

RESET = "\033[0m"

def image_to_ascii(path, width=100, color=True):
    try:
        image = Image.open(path)
    except Exception as e:
        print(f"Unable to open image: {e}")
        return

    rgb_image = resize_image(image.convert("RGB"), width)
    gray_image = grayify(rgb_image)
    ascii_str = pixels_to_ascii(gray_image)

    pixels = list(rgb_image.getdata())
    img_width = rgb_image.width

    result = []
    for i in range(0, len(ascii_str), img_width):
        line_chars = ascii_str[i:i + img_width]
        line_pixels = pixels[i:i + img_width]
        if color:
            line = "".join(
                f"{get_color(*p)}{c}" for c, p in zip(line_chars, line_pixels)
            ) + RESET
        else:
            line = line_chars
        result.append(line)

    print("\n".join(result))

def main():
    parser = argparse.ArgumentParser(description="Convert an image to ASCII art in your terminal")
    parser.add_argument("image", help="Path to the image file")
    parser.add_argument("-w", "--width", type=int, default=100, help="Output width in characters")
    parser.add_argument("--no-color", action="store_true", help="Disable colored output")
    args = parser.parse_args()

    image_to_ascii(args.image, width=args.width, color=not args.no_color)

if __name__ == "__main__":
    main()
