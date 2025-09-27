import spacy

nlp = spacy.load("en_core_web_sm")

def extract_medicine_names(text: str):
    doc = nlp(text)
    medicines = [ent.text for ent in doc.ents if ent.label_ in ["PRODUCT", "ORG", "GPE", "PERSON"]]
    return medicines
