import cv2

PATH = "bird.jpg"

img = cv2.imread(PATH)

cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)

cv2.imshow("Imagem", img)

cv2.waitKey(0)

cv2.destroyAllWindows()