# Import libraries
import cv2
import numpy as np

# -------------------------------
# Read the image
# -------------------------------
img = cv2.imread("cameraman.png")
print("Original Image Shape:", img.shape)
cv2.imshow("Original Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 1. Gaussian Blur (for Gaussian noise)
# -------------------------------
gaussian_blur = cv2.GaussianBlur(img, (5, 5), 0)
cv2.imshow("Gaussian Blur", gaussian_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 2. Median Blur (for salt-and-pepper noise)
# -------------------------------
median_blur = cv2.medianBlur(img, 5)
cv2.imshow("Median Blur", median_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 3. Bilateral Filter (smooths while keeping edges sharp)
# -------------------------------
bilateral = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)
cv2.imshow("Bilateral Filter", bilateral)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 4. Non-Local Means Denoising (best for preserving textures)
# -------------------------------
# For colored images
nlm_denoise = cv2.fastNlMeansDenoisingColored(img, None, h=10, hColor=10, templateWindowSize=7, searchWindowSize=21)
cv2.imshow("Non-Local Means Denoising", nlm_denoise)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 5. Convert to Grayscale and Denoise
# -------------------------------
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
nlm_gray = cv2.fastNlMeansDenoising(gray, None, h=10, templateWindowSize=7, searchWindowSize=21)
cv2.imshow("Grayscale Non-Local Means Denoising", nlm_gray)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("Noise Reduction Completed!")
