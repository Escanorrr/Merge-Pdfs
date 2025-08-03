import os
from PyPDF2 import PdfMerger

# 📁 Path to your folder with PDFs (example: Desktop\MyPDFs)
folder_path = os.path.expanduser(r"C:\Users\user\Desktop\folder_name")  # 🔁 Replace with your folder name

# Create a merger object
merger = PdfMerger()

# Sort filenames to keep order consistent (optional)
pdf_files = sorted([
    f for f in os.listdir(folder_path)
    if f.lower().endswith('.pdf')
])

# Iterate and append each PDF
for filename in pdf_files:
    full_path = os.path.join(folder_path, filename)
    print(f"Adding: {filename}")
    merger.append(full_path)

# Output file path
output_path = os.path.join(folder_path, "merged_output.pdf")
merger.write(output_path)
merger.close()

print(" Merged PDF saved as: {output_path}")
