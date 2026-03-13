import cv2, numpy as np

PATH = "bird.jpg"

img = cv2.imread(PATH)

img_blur = cv2.GaussianBlur(img, (3, 3), 0)

sobel_x_16 = cv2.Sobel(img_blur, ddepth=cv2.CV_16S, dx=1, dy=0, ksize=3)

sobel_x = cv2.convertScaleAbs(sobel_x_16)

sobel_y_16 = cv2.Sobel(img_blur, cv2.CV_16S, dx=0, dy=1, ksize=3)

sobel_y = cv2.convertScaleAbs(sobel_y_16)

sobel_comb = cv2.addWeighted(sobel_x, 0.5, sobel_y, 0.5, 0)

cv2.imshow("Original", img)
cv2.imshow("Sobel X", sobel_x)
cv2.imshow("Sobel Y", sobel_y)
cv2.imshow("Sobel Combinado", sobel_comb)

cv2.waitKey(0)

cv2.destroyAllWindows()