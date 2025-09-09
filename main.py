import re

def clean_text(text: str) -> str:

    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\s+([,.!?;:])', r'\1', text)
    text = re.sub(r'([,.!?;:])([^\s])', r'\1 \2', text)
    text = text.lower()
    sentences = re.split(r'([.!?])', text)
    sentences = [s.strip().capitalize() if i % 2 == 0 else s for i, s in enumerate(sentences)]
    text = ''.join(sentences)


    replacements = {
        "python": "Python",
        "pep8": "PEP8",
        "json": "JSON",
        "writed": "wrote",
        "dissapard": "disappeared",
        "maked": "made",
        "was fail": "failed",
        "student": "students",
        "company project": "company project",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)

    return text.strip()


def process_file(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    cleaned = clean_text(content)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(cleaned)
        print(cleaned)


if __name__ == "__main__":
    process_file("Data.txt")
