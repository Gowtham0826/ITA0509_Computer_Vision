from pathlib import Path

import cv2
import numpy as np


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

kernel = np.ones((5, 5), dtype=np.uint8)
dilated = cv2.dilate(image, kernel, iterations=1)
cv2.imshow("Original Image", image)
cv2.imshow("Image Dilation", dilated)
output_path = image_path.parent / "Exp8_Image_Dilation_Output.jpg"
if not cv2.imwrite(str(output_path), cv2.hconcat([image, dilated])):
    raise SystemExit(f"Could not save output image: {output_path}")
cv2.waitKey(0)
cv2.destroyAllWindows()
