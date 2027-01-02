import cv2

# Read image
img = cv2.imread(r"C:\Users\Arjun Basava\OneDrive\Documents\Open CV\photo.jpeg")

if img is None:
    print("Image not found!")

else:
    # Rotate images
    rotate90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    rotate180 = cv2.rotate(img, cv2.ROTATE_180)
    rotate270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Resize images
    small90 = cv2.resize(rotate90, (300, 200))
    small180 = cv2.resize(rotate180, (300, 200))
    small270 = cv2.resize(rotate270, (300, 200))

    # Display images
    cv2.imshow("Original Image", cv2.resize(img, (300, 200)))
    cv2.imshow("90 Degree Rotation", small90)
    cv2.imshow("180 Degree Rotation", small180)
    cv2.imshow("270 Degree Rotation", small270)

    # Save images
    cv2.imwrite("rotate90.jpg", rotate90)
    cv2.imwrite("rotate180.jpg", rotate180)
    cv2.imwrite("rotate270.jpg", rotate270)

    print("Images rotated and saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
