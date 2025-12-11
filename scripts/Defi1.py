import cvzone
from cvzone.ColorModule import ColorFinder
import cv2
import socket

cap = cv2.VideoCapture(0) 
cap.set(3, 1280) 
cap.set(4, 720)  

myColorFinder = ColorFinder(False) 


hsvVals = {'hmin': 65, 'smin': 59, 'vmin': 53, 'hmax': 98, 'smax': 255, 'vmax': 255}

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
serverAddressPort = ("127.0.0.1", 5053) 
while True:
    success, img = cap.read()
    if not success:
        break

    h, w, _ = img.shape

    imgColor, mask = myColorFinder.update(img, hsvVals)

   
    imgContour, contours = cvzone.findContours(img, mask, minArea=1000)

    if contours:
        data = contours[0]['center'] 
        area = contours[0]['area']   
        
        data.append(int(area)) 
        
        data[1] = h - data[1]

        
        sock.sendto(str.encode(str(data)), serverAddressPort)

    
    imgContour = cv2.resize(imgContour, (0, 0), None, 0.5, 0.5)
    cv2.imshow("ImageContour", imgContour)


    cv2.waitKey(1)