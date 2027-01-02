import cv2

img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\Screenshot 2026-12-31 175930.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", gray)

cv2.imwrite("gray.jpg", gray)

cv2.waitKey(0)
cv2.destroyAllWindows()
