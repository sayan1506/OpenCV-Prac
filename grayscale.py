import cv2
img = cv2.imread('Sayan.jpeg')
if img is None:
    print('Could not open or find the image')
elif img is not None:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Grayscale Image', gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print('Unexpected error occurred while processing the image')