import cv2

img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\Screenshot 2026-12-31 175930.png")

h, w = img.shape[:2]

small = cv2.resize(img, (w//2, h//2))
big = cv2.resize(img, (w*2, h*2))

cv2.imshow("Original", img)
cv2.imshow("Half Size", small)
cv2.imshow("Double Size", big)

cv2.imwrite("small.jpg", small)
cv2.imwrite("big.jpg", big)

cv2.waitKey(0)
cv2.destroyAllWindows()
