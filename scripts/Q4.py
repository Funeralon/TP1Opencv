import cv2 as cv
import numpy as np

img = cv.imread('images/chienchauve.jpg')  
if img is None:
    raise FileNotFoundError("L'image 'chienchauve.jpg' est introuvable.")

# RGB (déjà sous forme BGR avec OpenCV)
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('RGB', rgb)

# HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV', hsv)

# YUV
yuv = cv.cvtColor(img, cv.COLOR_BGR2YUV)
cv.imshow('YUV', yuv)

# Lab
lab = cv.cvtColor(img, cv.COLOR_BGR2Lab)
cv.imshow('CIE-Lab', lab)

# CMY (conversion manuelle à partir de RGB)
cmy = 255 - rgb
cv.imshow('CMY', cmy)

# XYZ
xyz = cv.cvtColor(img, cv.COLOR_BGR2XYZ)
cv.imshow('XYZ', xyz)

cv.waitKey(0)
cv.destroyAllWindows()
