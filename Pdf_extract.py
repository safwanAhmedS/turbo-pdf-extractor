import fitz  # PyMuPDF
import os

PDF_FOLDER = r"E:\Safwan\DPR_PDFS"        # Folder containing all DPR PDFs
OUTPUT_TXT = r"E:\Safwan\DPR_OUTPUT.txt"  # Single appended output file

# Orange background detection range (normalized RGB)
ORANGE_RANGE = {
    "r": (0.9, 1.0),
    "g": (0.4, 0.8),
    "b": (0.0, 0.3)
}

def is_orange(rgb):
    if not rgb:
        return False
    r, g, b = rgb
    return (
        ORANGE_RANGE["r"][0] <= r <= ORANGE_RANGE["r"][1] and
        ORANGE_RANGE["g"][0] <= g <= ORANGE_RANGE["g"][1] and
        ORANGE_RANGE["b"][0] <= b <= ORANGE_RANGE["b"][1]
    )

def extract_orange_text(pdf_path):
    doc = fitz.open(pdf_path)
    results = []

    for page_no in range(min(2, len(doc))):
        page = doc[page_no]

        for d in page.get_drawings():
            fill = d.get("fill")
            if fill and is_orange(fill):
                rect = fitz.Rect(d["rect"])
                text = page.get_text("text", clip=rect).strip()
                if text:
                    results.append(text)

    doc.close()
    return results

def process_all_pdfs():
    with open(OUTPUT_TXT, "a", encoding="utf-8") as out_file:

        for file in sorted(os.listdir(PDF_FOLDER)):
            if not file.lower().endswith(".pdf"):
                continue

            pdf_path = os.path.join(PDF_FOLDER, file)
            points = extract_orange_text(pdf_path)

            if not points:
                continue

            # Heading = PDF filename (no extension)
            out_file.write(f"\n{os.path.splitext(file)[0]}\n\n")

            for p in points:
                out_file.write(p.strip() + "\n")

if __name__ == "__main__":
    process_all_pdfs()
    print("Bulk DPR extraction completed successfully.")
