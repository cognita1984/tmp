#!/usr/bin/env python3
import docx
import sys

def extract_text_from_docx(file_path):
    """Extract text from a .docx file"""
    doc = docx.Document(file_path)
    full_text = []

    for para in doc.paragraphs:
        full_text.append(para.text)

    # Also extract text from tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                full_text.append(cell.text)

    return '\n'.join(full_text)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extract_docx.py <file.docx>")
        sys.exit(1)

    file_path = sys.argv[1]
    text = extract_text_from_docx(file_path)
    print(text)
