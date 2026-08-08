from pdf_extractor import extract_text_from_pdf

pdf_path = r"C:\Users\vendr\Downloads\HACK TO SKILLS\resume-matching-system\ct20.pdf"

with open(pdf_path, "rb") as file:
    text = extract_text_from_pdf(file)

print(text)