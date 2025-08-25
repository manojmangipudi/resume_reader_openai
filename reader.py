import PyPDF2
from openai import OpenAI
import os
from dotenv import load_dotenv


load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# Check the key

if not api_key:
    print("No API key was found - please head over to the troubleshooting notebook in this folder to identify & fix!")
elif not api_key.startswith("sk-proj-"):
    print("An API key was found, but it doesn't start sk-proj-; please check you're using the right key - see troubleshooting notebook")
elif api_key.strip() != api_key:
    print("An API key was found, but it looks like it might have space or tab characters at the start or end - please remove them - see troubleshooting notebook")
else:
    print("API key found and looks good so far!")

# Initialize OpenAI client (make sure you set OPENAI_API_KEY in your environment)
client = OpenAI()

def extract_text_from_pdf(pdf_path):
    # Extract text from PDF file.
    text = ""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

def summarize_resume(text):
    # Use OpenAI to summarize resume text.
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or gpt-4o / gpt-3.5-turbo
        messages=[
            {"role": "system", "content": "You are an expert career coach who summarizes resumes."},
            {"role": "user", "content": f"Summarize this resume in 5-7 bullet points:\n\n{text}"}
        ],
        temperature=0.5,
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    pdf_path = "C:/Users/manoj/04_practice_projects/resume_reader_openai/CV_manoj.pdf" 
    resume_text = extract_text_from_pdf(pdf_path)
    #print("Extracted Resume Text (first 500 chars):")
    #print(resume_text[:500])  # show a preview of the text
    summary = summarize_resume(resume_text)
    print("Resume Summary:")
    print(summary)

