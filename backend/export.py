import subprocess

def md_to_docx(input_file):
    subprocess.run(["pandoc", input_file, "-o", "output.docx"])

def md_to_pdf(input_file):
    subprocess.run(["pandoc", input_file, "-o", "output.pdf"])
