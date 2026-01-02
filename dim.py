import cv2
img = cv2.imread('Sayan.jpeg')
if img is None:
    print('Could not open or find the image')
elif img is not None:
    h, w, c = img.shape
    print(f'Image shape: {h}x{w}x{c}')