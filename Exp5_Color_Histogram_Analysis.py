from pathlib import Path

import cv2
import matplotlib.pyplot as plt


image_path = Path(__file__).resolve().parent / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    raise SystemExit(f"Could not read image: {image_path}")

cv2.imshow("Image for Color Histogram", image)
colors = ("b", "g", "r")
for channel, color in enumerate(colors):
    histogram = cv2.calcHist([image], [channel], None, [256], [0, 256])
    plt.plot(histogram, color=color, label=f"{color.upper()} channel")

plt.title("RGB Color Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Pixel Count")
plt.xlim([0, 256])
plt.legend()
plt.tight_layout()
output_path = image_path.parent / "Exp5_Color_Histogram_Analysis_Output.jpg"
plt.savefig(output_path, dpi=150)
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()
