from pypdf import PdfReader
import sys

def extract_text(pdf_path, output_txt):
    try:
        reader = PdfReader(pdf_path)
        with open(output_txt, 'w', encoding='utf-8') as f:
            for page in reader.pages:
                f.write(page.extract_text())
                f.write("\n\n")
        print(f"Successfully extracted text to {output_txt}")
    except Exception as e:
        print(f"Error extracting text: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_pdf.py <pdf_path> <output_txt>")
        sys.exit(1)
    
    extract_text(sys.argv[1], sys.argv[2])
