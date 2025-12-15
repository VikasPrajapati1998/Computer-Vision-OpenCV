# Import libraries
import cv2
import numpy as np

# -------------------------------
# Read the image
# -------------------------------
img = cv2.imread("cameraman.png", cv2.IMREAD_GRAYSCALE)
print("Original Image Shape:", img.shape)
cv2.imshow("Original Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Threshold the image to binary (required for morphological operations)
_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
cv2.imshow("Binary Image", binary)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# Define the kernel (structuring element)
# -------------------------------
kernel = np.ones((5, 5), np.uint8)

# -------------------------------
# 1. Erosion (shrinks bright areas)
# -------------------------------
erosion = cv2.erode(binary, kernel, iterations=1)
cv2.imshow("Erosion", erosion)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 2. Dilation (expands bright areas)
# -------------------------------
dilation = cv2.dilate(binary, kernel, iterations=1)
cv2.imshow("Dilation", dilation)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 3. Opening (Erosion followed by Dilation – removes small noise)
# -------------------------------
opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
cv2.imshow("Opening", opening)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 4. Closing (Dilation followed by Erosion – closes small holes)
# -------------------------------
closing = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
cv2.imshow("Closing", closing)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 5. Morphological Gradient (difference between dilation and erosion)
# -------------------------------
gradient = cv2.morphologyEx(binary, cv2.MORPH_GRADIENT, kernel)
cv2.imshow("Morphological Gradient", gradient)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 6. Top-hat (original image minus opening – enhances bright regions)
# -------------------------------
tophat = cv2.morphologyEx(binary, cv2.MORPH_TOPHAT, kernel)
cv2.imshow("Top-hat", tophat)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 7. Black-hat (closing minus original image – enhances dark regions)
# -------------------------------
blackhat = cv2.morphologyEx(binary, cv2.MORPH_BLACKHAT, kernel)
cv2.imshow("Black-hat", blackhat)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("Morphological Operations Completed!")
