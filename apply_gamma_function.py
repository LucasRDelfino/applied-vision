import cv2, numpy as np

PATH = "figura08.png"

img = cv2.imread(PATH)

img_normalizada = img.astype(np.float32) / 255.0

img_gamma = 1 * np.power(img_normalizada, 1.5)

img_gamma = np.clip(img_gamma *255,0,255).astype(np.uint8)

cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)

cv2.imshow("Imagem", img_gamma)

cv2.waitKey(0)

cv2.destroyAllWindows()