from pathlib import Path

import cv2


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

height, width = image.shape[:2]
bigger = cv2.resize(image, (width * 2, height * 2))
smaller = cv2.resize(image, (width // 2, height // 2))
cv2.imshow("Original Image", image)
cv2.imshow("Bigger Image (2x)", bigger)
cv2.imshow("Smaller Image (0.5x)", smaller)
panel_size = (600, 369)
panels = [
    cv2.resize(panel, panel_size)
    for panel in (image, bigger, smaller)
]
for panel, title in zip(panels, ("Original", "Bigger (2x)", "Smaller (0.5x)")):
    cv2.putText(panel, title, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
output_path = image_path.parent / "Exp9_Image_Scaling_Output.jpg"
if not cv2.imwrite(str(output_path), cv2.hconcat(panels)):
    raise SystemExit(f"Could not save output image: {output_path}")
cv2.waitKey(0)
cv2.destroyAllWindows()
