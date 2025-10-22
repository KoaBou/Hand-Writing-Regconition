import os
os.environ['TESSDATA_PREFIX'] = '/usr/share/tesseract-ocr/4.00/tessdata'
print(os.environ.get('TESSDATA_PREFIX'))

import pytesseract
import cv2

img = cv2.imread('data/image.png', cv2.IMREAD_GRAYSCALE)
text = pytesseract.image_to_string(img, lang='vie')
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(text)
print(text)
