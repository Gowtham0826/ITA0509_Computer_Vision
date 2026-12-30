from pathlib import Path

import cv2


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

blurred = cv2.GaussianBlur(image, (7, 7), 0)
cv2.imshow("Original Image", image)
cv2.imshow("Gaussian Blur", blurred)
output_path = image_path.parent / "Exp2_Gaussian_Blur_Output.jpg"
if not cv2.imwrite(str(output_path), cv2.hconcat([image, blurred])):
    raise SystemExit(f"Could not save output image: {output_path}")
cv2.waitKey(0)
cv2.destroyAllWindows()
