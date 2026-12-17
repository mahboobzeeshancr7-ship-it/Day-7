import cv2
import matplotlib.pyplot as plt


image = cv2.imread("example.jpg")

#brightness

brightness_matrix = np.ones(image.shape) * 100
brightened_image = cv2.add(image, brightness_matrix)

#crop

height = image.shape[0]
width = image.shape[1]

center = (width // 2, height // 2)

matrix = cv2.getRotationMatrix2D(center, 45, 1.0)

rotated_image = cv2.warpAffine(image, matrix, (width, height))
cvted_img = cv2.cvtColor(rotated_image, cv2.COLOR_BGR2RGB)

#rotatation

cropped_image = image[10:100 , 10:100]

plt.imshow(cropped_image)

plt.show()