from pathlib import Path

import cv2


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
cv2.imshow("Original Image", image)
cv2.imshow("90 Degree Clockwise Rotation", rotated)
output_path = image_path.parent / "Exp10_90_Degree_Clockwise_Rotation_Output.jpg"
top = (rotated.shape[0] - image.shape[0]) // 2
bottom = rotated.shape[0] - image.shape[0] - top
padded_image = cv2.copyMakeBorder(image, top, bottom, 0, 0, cv2.BORDER_CONSTANT)
if not cv2.imwrite(str(output_path), cv2.hconcat([padded_image, rotated])):
    raise SystemExit(f"Could not save output image: {output_path}")
cv2.waitKey(0)
cv2.destroyAllWindows()
