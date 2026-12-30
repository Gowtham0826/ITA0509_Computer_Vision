from pathlib import Path

import cv2


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

edges = cv2.Canny(image, 100, 200)
cv2.imshow("Original Image", image)
cv2.imshow("Canny Edges", edges)
output_path = image_path.parent / "Exp3_Canny_Edge_Detection_Output.jpg"
output_image = cv2.hconcat([image, cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)])
if not cv2.imwrite(str(output_path), output_image):
    raise SystemExit(f"Could not save output image: {output_path}")
cv2.waitKey(0)
cv2.destroyAllWindows()
