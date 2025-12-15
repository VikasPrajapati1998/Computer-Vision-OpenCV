# Import libraries
import cv2
import numpy as np

# -------------------------------
# Read the image
# -------------------------------
img = cv2.imread("cameraman.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Original Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 1. Edge Detection using Canny
# -------------------------------
edges = cv2.Canny(gray, 100, 200)
cv2.imshow("Canny Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 2. Corner Detection using Harris
# -------------------------------
gray_float = np.float32(gray)
harris_corners = cv2.cornerHarris(gray_float, blockSize=2, ksize=3, k=0.04)

# Dilate corner points for better visualization
harris_corners = cv2.dilate(harris_corners, None)
img_harris = img.copy()
img_harris[harris_corners > 0.01 * harris_corners.max()] = [0, 0, 255]  # mark corners red
cv2.imshow("Harris Corners", img_harris)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 3. Shi-Tomasi Corner Detection (Good Features to Track)
# -------------------------------
corners = cv2.goodFeaturesToTrack(gray, maxCorners=100, qualityLevel=0.01, minDistance=10)
corners = np.int8(corners)
img_shi_tomasi = img.copy()
for i in corners:
    x, y = i.ravel()
    cv2.circle(img_shi_tomasi, (x, y), 3, (0, 255, 0), -1)
cv2.imshow("Shi-Tomasi Corners", img_shi_tomasi)
cv2.waitKey(0)
cv2.destroyAllWindows()

# -------------------------------
# 4. Feature Detection and Description using ORB
# -------------------------------
# ORB = Oriented FAST and Rotated BRIEF
orb = cv2.ORB_create()
keypoints, descriptors = orb.detectAndCompute(gray, None)

# Draw keypoints
img_orb = cv2.drawKeypoints(img, keypoints, None, color=(0, 255, 0), flags=0)
cv2.imshow("ORB Keypoints", img_orb)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("ORB Descriptors Shape:", descriptors.shape)

# -------------------------------
# 5. Feature Detection using SIFT (if available in your OpenCV version)
# -------------------------------
# OpenCV supports SIFT
sift = cv2.SIFT_create()
keypoints_sift, descriptors_sift = sift.detectAndCompute(gray, None)
img_sift = cv2.drawKeypoints(img, keypoints_sift, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
cv2.imshow("SIFT Keypoints", img_sift)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("SIFT Descriptors Shape:", descriptors_sift.shape)

print("Feature Extraction Completed!")
