import PyPDF2
import ollama

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

def summarize_resume(text, model="llama3.2:latest"):  # you can replace with the model you pulled (e.g. "mistral", "phi3", etc.)
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": "You are an expert career coach who summarizes resumes."},
            {"role": "user", "content": f"Summarize this resume in 5-7 bullet points:\n\n{text}"}
        ]
    )
    return response["message"]["content"].strip()

if __name__ == "__main__":
    pdf_path = "C:/Users/manoj/04_practice_projects/resume_reader_openai/CV_manoj.pdf"
    resume_text = extract_text_from_pdf(pdf_path)

    print("Extracted Resume Text (first 300 chars):\n", resume_text[:300], "\n---\n")

    if resume_text.strip():
        summary = summarize_resume(resume_text, model="llama3.2")  # change model name if needed
        print("Resume Summary:\n")
        print(summary)
    else:
        print("No text extracted from the PDF. Try pdfplumber instead of PyPDF2.")