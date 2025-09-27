import easyocr
import pandas as pd
from fuzzywuzzy import fuzz
import cv2

# Load inventory CSV
inventory = pd.read_csv('medicine_inventory.csv')

# Initialize OCR Reader
reader = easyocr.Reader(['en'])

# Path to image
img_path = "temp_image.png"

# Check if image exists
img = cv2.imread(img_path)
if img is None:
    print("❌ Image not found!")
    exit()
else:
    print("✅ Image loaded!")

# OCR function
def extract_text_from_image(image_path):
    results = reader.readtext(image_path)
    extracted_text = [text for (_, text, _) in results]
    return extracted_text

# Availability check function
def check_availability(ocr_medicines):
    found = []
    not_found = []
    
    for med in ocr_medicines:
        match_found = False
        for known_med in inventory['medicine_name']:
            similarity = fuzz.partial_ratio(med.lower(), known_med.lower())
            if similarity >= 80:
                availability = inventory[inventory['medicine_name'] == known_med]['available'].values[0]
                found.append((med, known_med, availability))
                match_found = True
                break
        if not match_found:
            not_found.append((med, 'Not found'))
    
    return found, not_found

# Run OCR + availability
if __name__ == "__main__":
    ocr_output = extract_text_from_image(img_path)

    print("\n🔍 OCR Detected Medicines:")
    print(ocr_output)

    found, not_found = check_availability(ocr_output)

    print("\n✔ Matched & Availability:")
    for original, matched, status in found:
        print(f"{original} → {matched} → Available: {status}")

    print("\n❌ Not Found:")
    for original, msg in not_found:
        print(f"{original} → {msg}")
