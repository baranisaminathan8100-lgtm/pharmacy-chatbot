import cv2
import easyocr

# Path to your image
img_path = "temp_image.png"



# ✅ Test if the image can be loaded
img = cv2.imread(img_path)
if img is None:
    print("❌ Image not found or cannot be opened!")
else:
    print("✅ Image loaded successfully!")

# Initialize EasyOCR reader
reader = easyocr.Reader(['en'])  # 'en' for English

def extract_text_from_image(image_path):
    # Use EasyOCR to read text from the image
    results = reader.readtext(image_path)
    
    # Extract only detected text (ignore bounding boxes and confidence scores)
    extracted_text = [text for (_, text, _) in results]
    
    return extracted_text

# Example usage
if __name__ == "__main__":
    medicines = extract_text_from_image(img_path)
    print("Detected Medicines:", medicines)
