from pathlib import Path
from pypdf import PdfReader

RESUME_PATH = Path(__file__).parent / "resume.pdf"


def read_resume(path):
    if not path.exists():
        raise FileNotFoundError("Resume file not found.")

    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text = text + page.extract_text() + "\n"

    if text.strip() == "":
        raise ValueError("No text found. The PDF may be a scanned picture.")

    return text


if __name__ == "__main__":
    print(read_resume(RESUME_PATH))