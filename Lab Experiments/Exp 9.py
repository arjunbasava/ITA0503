import cv2

img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\Screenshot 2026-12-31 175930.png")

if img is not None:
    h, w, c = img.shape

    print("Image loaded successfully")
    print("Width:", w)
    print("Height:", h)
    print("Channels:", c)

    cv2.imshow("Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found")
