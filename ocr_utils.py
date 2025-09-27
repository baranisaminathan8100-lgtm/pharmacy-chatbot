from PIL import Image
import pytesseract
import io
import cv2
import numpy as np

def extract_text_from_image(file_bytes: bytes) -> str:
    # Convert bytes to OpenCV image
    npimg = np.frombuffer(file_bytes, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    # Convert to PIL Image and extract text
    pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    text = pytesseract.image_to_string(pil_img)
    return text.strip()
     