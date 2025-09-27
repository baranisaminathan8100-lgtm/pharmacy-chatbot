import pandas as pd
from fuzzywuzzy import fuzz

# Load inventory CSV
inventory = pd.read_csv('medicine_inventory.csv')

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

# ✅ Example usage
if __name__ == "__main__":
    # Replace this with actual output from OCR
    ocr_output = ["bascid", "crocen", "paracitamol"]

    found, not_found = check_availability(ocr_output)

    print("\n✔ Matched & Availability:")
    for original, matched, status in found:
        print(f"{original} → {matched} → Available: {status}")

    print("\n❌ Not Found:")
    for original, msg in not_found:
        print(f"{original} → {msg}")
