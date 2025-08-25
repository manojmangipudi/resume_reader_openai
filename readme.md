# Resume Reader with OpenAI

This project extracts text from a PDF resume and summarizes it using OpenAI's GPT models.

## Features

- Extracts text from PDF resumes
- Summarizes resumes into 5-7 bullet points using OpenAI GPT
- Simple command-line interface

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies

## Setup

1. **Clone the repository:**
   ```sh
   git clone https://github.com/yourusername/resume_reader_openai.git
   cd resume_reader_openai
   ```

2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key:**
   - Create a `.env` file in the project root:
     ```
     OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
     ```
   - Replace with your actual OpenAI API key.

4. **Add your resume PDF:**
   - Place your resume PDF in the project folder and update the path in `reader.py` if needed.

## Usage

Run the script:

```sh
python reader.py
```

You will see a summary of your resume in the terminal.

## Notes

- Make sure your OpenAI API key is valid and has access to the required