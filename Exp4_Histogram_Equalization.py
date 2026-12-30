from pathlib import Path

import cv2


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
equalized = cv2.equalizeHist(grayscale)
cv2.imshow("Grayscale Image", grayscale)
cv2.imshow("Histogram Equalization", equalized)
output_path = image_path.parent / "Exp4_Histogram_Equalization_Output.jpg"
output_image = cv2.hconcat([
    cv2.cvtColor(grayscale, cv2.COLOR_GRAY2BGR),
    cv2.cvtColor(equalized, cv2.COLOR_GRAY2BGR),
])
if not cv2.imwrite(str(output_path), output_image):
    raise SystemExit(f"Could not save output image: {output_path}")
cv2.waitKey(0)
cv2.destroyAllWindows()
