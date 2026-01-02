import cv2
img = cv2.imread('Sayan.jpeg')

cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), 10) # Draw rectangle
cv2.circle(img, (300, 300), 100, (255, 0, 0), 1) # Draw unfilled circle
cv2.circle(img, (500, 300), 50, (0, 0, 255), -1) # Draw filled circle
cv2.ellipse(img, (400, 100), (100, 50), 0, 0, 270, (255, 255, 0), 5) # Draw ellipse
cv2.putText(img, 'OpenCV Shapes Sayan', (50, 400), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2) # Put text
cv2.imshow('Image with Shapes', img)
cv2.imwrite('Shapes_Sayan.jpeg', img)
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()