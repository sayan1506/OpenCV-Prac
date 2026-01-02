import cv2
img = cv2.imread('Sayan.jpeg', cv2.IMREAD_GRAYSCALE)

edge_img = cv2.Canny(img, 50, 150) # Applying Canny edge detection (threshold1=50, threshold2=150)

ret, edge_img = cv2.threshold(edge_img, 127, 255, cv2.THRESH_BINARY)

cv2.imshow('Edge Detected Image', edge_img)
cv2.imwrite('Edge_Detected_Sayan.jpeg', edge_img)
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()