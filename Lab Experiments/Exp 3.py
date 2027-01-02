import cv2

img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\Screenshot 2026-12-31 175930.png")

nearest = cv2.resize(img, (300, 300), interpolation=cv2.INTER_NEAREST)
bilinear = cv2.resize(img, (300, 300), interpolation=cv2.INTER_LINEAR)
bicubic = cv2.resize(img, (300, 300), interpolation=cv2.INTER_CUBIC)

cv2.imshow("Nearest", nearest)
cv2.imshow("Bilinear", bilinear)
cv2.imshow("Bicubic", bicubic)

cv2.waitKey(0)
cv2.destroyAllWindows()
