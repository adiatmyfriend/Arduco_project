import cv2
import os

dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
img = cv2.aruco.generateImageMarker(dictionary,40 , 400)

path = os.path.abspath("marker150.png")
ok = cv2.imwrite(path, img)

print("Saved:", ok)
print("Location:", path)