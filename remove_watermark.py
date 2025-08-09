import cv2
import numpy as np


def remove_watermark(image_path, mask_path, output_path):
    # Load the original image and the mask
    image = cv2.imread(image_path)
    mask = cv2.imread(mask_path, 0)  # Load mask as grayscale

    # Use inpainting to remove watermark
    result = cv2.inpaint(image, mask, 3, cv2.INPAINT_TELEA)

    # Save the result
    cv2.imwrite(output_path, result)
    print(f"Watermark removed! Saved to {output_path}")


# Example usage:
remove_watermark(
    "input.jpg",      # Your original image
    "mask.png",       # Black background, white over watermark area
    "output.jpg"      # Result without watermark
)
