from rembg import remove
from PIL import Image
import os


def remove_watermark(input_path, output_path):
    # Open the image
    input_image = Image.open(input_path)

    # Remove watermark/background
    output_image = remove(input_image)

    # Save the new image
    output_image.save(output_path)
    print(f"✅ Watermark removed! Saved as {output_path}")


if __name__ == "__main__":
    file_path = input("Enter the path to your image: ").strip('"')
    if not os.path.exists(file_path):
        print("❌ File not found. Please check the path and try again.")
    else:
        output_file = "output_no_watermark.png"
        remove_watermark(file_path, output_file)
