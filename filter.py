import cv2 
import numpy as np
img = cv2.imread('Sayan.jpeg')
sharpen_kernel = np.array([[-1, -1, -1],
                           [-1, 9, -1],
                            [-1, -1, -1]])

blurred_img = cv2.GaussianBlur(img, (21, 21), 0)
median_blurred_img = cv2.medianBlur(img, 15)
sharpened_img = cv2.filter2D(img, -1, sharpen_kernel)
cv2.imshow('Original Image', img)
cv2.imshow('Blurred Image', blurred_img)
cv2.imshow('Median Blurred Image', median_blurred_img)
cv2.imshow('Sharpened Image', sharpened_img)

cv2.imwrite('Blurred_Sayan.jpeg', blurred_img)
cv2.imwrite('Median_Blurred_Sayan.jpeg', median_blurred_img)
cv2.imwrite('Sharpened_Sayan.jpeg', sharpened_img)
cv2.waitKey(0)
cv2.destroyAllWindows()