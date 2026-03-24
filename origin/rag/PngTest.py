from PIL import Image
import pytesseract

import cv2
import numpy as np

# 1. 读取图片
img = cv2.imread("data/test.png")

# 2. 转为灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. 二值化（非常重要！）
# 方法A：简单阈值（适合背景单纯的图）
_, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 方法B：自适应阈值（适合背景不均匀的图，通常效果更好）
# binary = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)

# 4. 放大图片（如果原图很小，Tesseract 会看不清）
# 假设放大2倍
scale = 2
width = int(binary.shape[1] * scale)
height = int(binary.shape[0] * scale)
resized = cv2.resize(binary, (width, height), interpolation=cv2.INTER_CUBIC)

# 5. 锐化（让字迹更清晰）
kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
sharpened = cv2.filter2D(resized, -1, kernel)

# 6. 现在使用这个处理后的图片去识别
text = pytesseract.image_to_string(sharpened, lang='chi_sim+eng', config='--psm 6')

print(text)