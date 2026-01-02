import cv2
img = cv2.imread('Sayan.jpeg')
m = cv2.getRotationMatrix2D((img.shape[1]//2, img.shape[0]//2), 90, 1)
rotated_img = cv2.warpAffine(img, m, (img.shape[1], img.shape[0]))
flipped_img = cv2.flip(rotated_img, 1) # Flip around y-axis
cv2.imshow('Rotated and Flipped Image', flipped_img)
cv2.imwrite('Rotated_Flipped_Sayan.jpeg', flipped_img)
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()