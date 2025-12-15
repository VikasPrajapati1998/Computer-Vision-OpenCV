# Import OpenCV library for image processing
import cv2

# Import NumPy for matrix operations
import numpy as np

# -------------------------------
# Read the image from file
# -------------------------------
# img = cv2.imread("lighthouse.jpg")
img = cv2.imread("cameraman.png")
print("Actual Image shape: ", img.shape)
cv2.imshow("Actual Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Get image height and width
rows, cols = img.shape[:2]
print("Shape of Image: ", rows, cols)

# -------------------------------
# 1. Image Resizing
# -------------------------------
# Resize image to 300x300 pixels
resized = cv2.resize(img, (500, 500))
print("Resized Image Shape: ", resized.shape)
cv2.imshow("Resized Image", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Resize image by scaling factors
scaled = cv2.resize(img, None, fx=0.5, fy=0.5)
print("Scaled Image Shape: ", scaled.shape)
cv2.imshow("Scaled Image", scaled)
cv2.waitKey(0)
cv2.destroyAllWindows()
print()

# -------------------------------
# 2. Image Translation (Shifting)
# -------------------------------
# Create translation matrix (shift right by 50, down by 30)
M_translate = np.float32([
    [1, 0, 50],   # x-direction shift
    [0, 1, 30]    # y-direction shift
])

# Apply translation
translated = cv2.warpAffine(img, M_translate, (cols, rows))
print("Actual Image: ", img.shape)
print("Transformation Image: ", translated.shape)
cv2.imshow("Translated Image", translated)
cv2.waitKey(0)
cv2.destroyAllWindows()


# -------------------------------
# 3. Image Rotation
# -------------------------------
# Create rotation matrix
# Rotate image by 45 degrees around center without scaling
M_rotate = cv2.getRotationMatrix2D(
    (cols / 2, rows / 2),  # center of rotation
    45,                    # angle in degrees
    1                      # scale factor
)

# Apply rotation
rotated = cv2.warpAffine(img, M_rotate, (cols, rows))
print("Actual Image: ", img.shape)
print("Rotated Image: ", rotated.shape)
cv2.imshow("Rotated Image", rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 4. Affine Transformation
# -------------------------------
# Select three points from the original image
pts1 = np.float32([[50, 50], [200, 50], [50, 200]])

# Define where those points should move
pts2 = np.float32([[10, 100], [200, 50], [100, 250]])

# Compute affine transformation matrix
M_affine = cv2.getAffineTransform(pts1, pts2)

# Apply affine transformation
affine = cv2.warpAffine(img, M_affine, (cols, rows))
print("Actual Image: ", img.shape)
print("Affine Image: ", affine.shape)
cv2.imshow("Affine Image", affine)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 5. Perspective Transformation
# -------------------------------
# Define four corner points of original image
pts1 = np.float32([[0, 0], [300, 0], [0, 300], [300, 300]])

# Define new positions for the corner points
pts2 = np.float32([[50, 50], [250, 30], [30, 270], [270, 280]])

# Compute perspective transformation matrix
M_perspective = cv2.getPerspectiveTransform(pts1, pts2)

# Apply perspective transformation
perspective = cv2.warpPerspective(img, M_perspective, (300, 300))
print("Actual Image: ", img.shape)
print("Perspective Image: ", perspective.shape)
cv2.imshow("Perspective Image", perspective)
cv2.waitKey(0)
cv2.destroyAllWindows()
print()

# -------------------------------
# 6. Color Space Conversion
# -------------------------------
# Convert BGR image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert BGR image to HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print("Actual Image: ", img.shape)
print("HSV Image: ", hsv.shape)
cv2.imshow("HSV Image", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()
print()

# -------------------------------
# 7. Image Flipping
# -------------------------------
# Flip image horizontally
flip_horizontal = cv2.flip(img, 1)
cv2.imshow("Flip Horizontal Image", flip_horizontal)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Flip image vertically
flip_vertical = cv2.flip(img, 0)
cv2.imshow("Flip Vertical Image", flip_vertical)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 8. Image Blurring
# -------------------------------
# Apply Gaussian blur to smooth the image
blur = cv2.GaussianBlur(img, (5, 5), 0)
cv2.imshow("Blur Image", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 9. Edge Detection
# -------------------------------
# Detect edges using Canny edge detector
edges = cv2.Canny(gray, 100, 200)
cv2.imshow("Edges Image", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

