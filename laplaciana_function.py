import cv2, numpy as np

PATH = "bird.jpg"

img = cv2.imread(PATH)

img_blur = cv2.GaussianBlur(img, (15, 15), 0)

lap = cv2.Laplacian(img_blur, ddepth=cv2.CV_16S, ksize=3)

lap_abs = cv2.convertScaleAbs(lap)

cv2.imshow("Imagem Original", img)
cv2.imshow("Blur", img_blur)
cv2.imshow("Laplaciana", lap_abs)

cv2.waitKey(0)

cv2.destroyAllWindows()

