import os
os.environ['TESSDATA_PREFIX'] = '/usr/share/tesseract-ocr/4.00/tessdata'
print(os.environ.get('TESSDATA_PREFIX'))

import pytesseract
import cv2
import time

img = cv2.imread('data/phieukham.png', cv2.IMREAD_GRAYSCALE)

start_time = time.time()
text = pytesseract.image_to_string(img, lang='vie')
end_time = time.time()
print(f"OCR processing time: {end_time - start_time:.2f} seconds")

with open('output/ocr_text.txt', 'w', encoding='utf-8') as f:
    f.write(text)

print("Extracted Text:")
print(text)
