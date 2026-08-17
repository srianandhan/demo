import cv2
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.putText(frame, "*",(200,200), cv2.FONT_HERSHEY_SIMPLEX, 3,  (0,0,255), 5)
    cv2.imshow("camera feed", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()