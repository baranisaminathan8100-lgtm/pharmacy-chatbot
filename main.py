from fastapi import FastAPI, UploadFile, File
from ocr_utils import extract_text_from_image
from nlp_utils import extract_medicine_names

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Pharmacy chatbot backend running!"}

@app.post("/upload-prescription/")
async def upload_prescription(file: UploadFile = File(...)):
    # Step 1: Extract text via OCR
    contents = await file.read()
    text = extract_text_from_image(contents)

    # Step 2: Extract medicine names using NLP
    medicines = extract_medicine_names(text)

    return {
        "extracted_text": text,
        "medicine_names": medicines
    }
