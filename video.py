import cv2

vid = cv2.VideoCapture(0)
frame_width = int(vid.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(vid.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('webcam_output.avi', codec, 20.0, (frame_width, frame_height))

while True:
    ret, frame = vid.read()
    if not ret:
        print("Failed to grab frame")
        break
    out.write(frame)
    cv2.imshow('Webcam Feed', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

out.release()
vid.release()
cv2.destroyAllWindows()