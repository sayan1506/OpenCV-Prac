import cv2
img = cv2.imread('Sayan.jpeg')

if img is None:
    print('Could not open or find the image')

else:
    pt1 = (100, 100)
    pt2 = (400, 400)
    color = (0, 255, 0) # Green color in BGR
    thickness = 3
    cv2.line(img, pt1, pt2, color, thickness)
    cv2.imshow('Image with Line', img)
    cv2.imwrite('Line_Sayan.jpeg', img)
    cv2.imshow('Original Image', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()