import cv2
import matplotlib.pyplot as plt

img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\Screenshot 2026-12-31 175930.png")

b, g, r = cv2.split(img)

plt.hist(b.ravel(), 256, [0, 256], color='blue')
plt.hist(g.ravel(), 256, [0, 256], color='green')
plt.hist(r.ravel(), 256, [0, 256], color='red')

plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
plt.show()

cv2.imshow("Blue Channel", b)
cv2.imshow("Green Channel", g)
cv2.imshow("Red Channel", r)

cv2.waitKey(0)
cv2.destroyAllWindows()
