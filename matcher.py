from pdf_extractor import extract_text_from_pdf
from gemini_services import match_resume


def analyze_resume(pdf_file, job_description):

    resume_text = extract_text_from_pdf(pdf_file)

    result = match_resume(
        resume_text,
        job_description
    )

    return result