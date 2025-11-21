#!/usr/bin/env python3
import PyPDF2
import sys

def extract_text_from_pdf(file_path):
    """Extract text from a PDF file"""
    full_text = []

    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)

        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            full_text.append(f"\n--- Page {page_num + 1} ---\n")
            full_text.append(text)

    return '\n'.join(full_text)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extract_pdf.py <file.pdf>")
        sys.exit(1)

    file_path = sys.argv[1]
    text = extract_text_from_pdf(file_path)
    print(text)
