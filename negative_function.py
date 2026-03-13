import cv2, numpy as np

PATH = "bird.jpg"

img = cv2.imread(PATH)

img_normalizada = img.astype(np.float32) / 255.0

img_negativa = 1 - img_normalizada

cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)

cv2.imshow("Imagem", img_negativa)

cv2.waitKey(0)

cv2.destroyAllWindows()