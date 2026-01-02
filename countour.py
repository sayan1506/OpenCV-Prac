import sys
import cv2

IMAGE_PATH = ''
img = cv2.imread(IMAGE_PATH, cv2.IMREAD_COLOR)

if img is None:
	raise FileNotFoundError(
		f"Could not read image: '{IMAGE_PATH}'. "
		"Check the filename/path and that the file exists in the working directory."
	)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

contours_result = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
if len(contours_result) == 2:
	contours, hierarchy = contours_result
else:
	_, contours, hierarchy = contours_result

for i, contour in enumerate(contours):
    print(f"Contour {i}: {contour.shape[0]} points")
	

cv2.drawContours(img, contours, -1, (0, 255, 0), 3)
cv2.imshow('Contours', img)
cv2.imwrite('Contours_Sayan.jpeg', img)
cv2.waitKey(0)
cv2.destroyAllWindows()