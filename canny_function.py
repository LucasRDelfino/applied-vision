import cv2, numpy as np

PATH = "bird.jpg"

img = cv2.imread(PATH)

img_blur = cv2.GaussianBlur(img, (3,3), 0)

# aplicar Canny
edges = cv2.Canny(img_blur, 100, 200)

# mostrar imagens
cv2.imshow("Original", img)
cv2.imshow("Canny", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()