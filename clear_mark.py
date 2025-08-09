import os
from rembg import remove
from PIL import Image


def clear_mark(input_path, output_path):
    # Open image
    with Image.open(input_path) as img:
        # Remove background/watermark
        result = remove(img)
        result.save(output_path)
        print(f"✅ Watermark removed and saved to {output_path}")


if __name__ == "__main__":
    # Change these paths for your test
    input_file = "test_image.jpg"     # Image with watermark
    output_file = "clean_image.png"   # Result image

    if not os.path.exists(input_file):
        print(f"❌ File '{input_file}' not found.")
    else:
        clear_mark(input_file, output_file)
