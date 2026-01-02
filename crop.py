import cv2
img = cv2.imread('Sayan.jpeg')
cropped_img = img[250:500, 300:600] # Cropping the image from y=250 to y=500 and x=300 to x=600
cv2.imshow('Cropped Image', cropped_img)
cv2.imwrite('Cropped_Sayan.jpeg', cropped_img)
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()