import cv2

img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\Screenshot 2026-12-31 175930.png")

rotated = cv2.rotate(img, cv2.ROTATE_180)

print("Original Size:", img.shape)
print("Rotated Size:", rotated.shape)

cv2.imshow("Original", img)
cv2.imshow("Rotated 180", rotated)

cv2.imwrite("rotated.jpg", rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()
