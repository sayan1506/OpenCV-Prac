import cv2
img = cv2.imread('Sayan.jpeg')
resized_img = cv2.resize(img, (300, 300))

cv2.imshow('Resized Image', resized_img)
cv2.imwrite('Resized_Sayan.jpeg', resized_img)
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()