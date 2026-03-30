import cv2
from matplotlib import pyplot as plt


input_image = cv2.imread('images/variant-1.jpg')


gray_image = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)

plt.imshow(gray_image, cmap='gray')
plt.title("Grayscale Image")
plt.axis("off")

plt.show()