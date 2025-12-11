import cv2
import numpy as np
from collections import deque

def main():
    cap = cv2.VideoCapture(0)

    points_dessin = deque(maxlen=1024)

    greenLower = (40, 70, 70)
    greenUpper = (80, 255, 255)

    print("Appuyez sur 'q' pour quitter.")
    print("Appuyez sur 'c' pour effacer le dessin.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        
       
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        mask = cv2.inRange(hsv, greenLower, greenUpper)

        
        mask = cv2.erode(mask, None, iterations=2)
        mask = cv2.dilate(mask, None, iterations=2)

        contours, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        center = None

        if len(contours) > 0:
            c = max(contours, key=cv2.contourArea)
            
            M = cv2.moments(c)
            if M["m00"] != 0:
                center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))

                cv2.circle(frame, center, 5, (0, 0, 255), -1)

        points_dessin.appendleft(center)

        for i in range(1, len(points_dessin)):
            if points_dessin[i - 1] is None or points_dessin[i] is None:
                continue
            
            cv2.line(frame, points_dessin[i - 1], points_dessin[i], (0, 255, 0), 2)

        cv2.imshow("Defi 2 - Dessin Virtuel", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("c"):
            points_dessin.clear()

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()