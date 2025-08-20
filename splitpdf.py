from PyPDF2 import PdfReader, PdfWriter
import os

def split_pdf_by_named_ranges(pdf_path, named_ranges):
    reader = PdfReader(pdf_path)
    base_path = os.path.dirname(pdf_path)

    for start, end, title in named_ranges:
        writer = PdfWriter()
        for i in range(start, end + 1):
            writer.add_page(reader.pages[i])
        
        # Create a safe filename
        safe_title = title.lower().replace(" ", "_").replace("-", "").replace("/", "_")
        output_filename = f"ai_engineering_split_{start}_{end}_{safe_title}.pdf"
        output_path = os.path.join(base_path, output_filename)

        with open(output_path, "wb") as f:
            writer.write(f)

        print(f"Created: {output_path}")

# File path (update if needed)
pdf_path = r"C:\00 - C_DRIVE\12 - KNOWLEDGE\07 - E- Books\AI Engineering.pdf"

# Define named ranges: (start_page, end_page, title)
named_ranges = [
    (0, 10, "Front Matter"),
    (11, 20, "Preface"),
    (21, 23, "Acknowledgments"),
    (24, 71, "Chapter 1 - Introduction"),
    (72, 135, "Chapter 2 - Foundation Models"),
    (136, 181, "Chapter 3 - Evaluation Methodology"),
    (182, 233, "Chapter 4 - Evaluate AI Systems"),
    (234, 275, "Chapter 5 - Prompt Engineering"),
    (276, 329, "Chapter 6 - RAG and Agents"),
    (330, 385, "Chapter 7 - Finetuning"),
    (386, 427, "Chapter 8 - Dataset Engineering"),
    (428, 471, "Chapter 9 - Inference Optimization"),
    (472, 517, "Chapter 10 - Architecture and User Feedback"),
    (518, 531, "Epilogue"),
   (532, total_pages - 1, "Index")  # dynamic,  # Adjust end if your file has fewer pages
]

# Run the split
split_pdf_by_named_ranges(pdf_path, named_ranges)
