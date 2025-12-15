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
# 1. Brightness and Contrast Adjustment
# -------------------------------
# alpha > 1 increases contrast, beta > 0 increases brightness
alpha = 1.5  # Contrast control (1.0-3.0)
beta = 50    # Brightness control (0-100)

bright_contrast = cv2.convertScaleAbs(img, alpha=alpha, beta=beta)
cv2.imshow("Brightness & Contrast Adjusted", bright_contrast)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 2. Histogram Equalization (for Grayscale)
# -------------------------------
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hist_eq = cv2.equalizeHist(gray)
cv2.imshow("Histogram Equalization", hist_eq)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 3. CLAHE (Contrast Limited Adaptive Histogram Equalization)
# -------------------------------
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
clahe_img = clahe.apply(gray)
cv2.imshow("CLAHE", clahe_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 4. Image Sharpening
# -------------------------------
# Create a sharpening kernel
kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])
sharpened = cv2.filter2D(img, -1, kernel)
cv2.imshow("Sharpened Image", sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 5. Smoothing / Denoising
# -------------------------------
# Gaussian Blur
gaussian_blur = cv2.GaussianBlur(img, (5, 5), 0)
cv2.imshow("Gaussian Blur", gaussian_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Median Blur (good for salt-and-pepper noise)
median_blur = cv2.medianBlur(img, 5)
cv2.imshow("Median Blur", median_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 6. Edge Enhancement (using Laplacian)
# -------------------------------
laplacian = cv2.Laplacian(gray, cv2.CV_64F)
laplacian = cv2.convertScaleAbs(laplacian)
cv2.imshow("Laplacian Edge Enhancement", laplacian)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 7. Gamma Correction
# -------------------------------
gamma = 1.5  # >1 brightens, <1 darkens
gamma_corrected = np.array(255*(img/255)**gamma, dtype='uint8')
cv2.imshow("Gamma Corrected Image", gamma_corrected)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 8. Image Smoothing with Bilateral Filter (keeps edges sharp)
# -------------------------------
bilateral = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)
cv2.imshow("Bilateral Filter", bilateral)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("Image Enhancement Completed!")
