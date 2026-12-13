import pymupdf4llm


def extract_pdf(pdf_path):
    markdown = pymupdf4llm.to_markdown(pdf_path)
    return markdown


md = extract_pdf(
    r"c:\Users\rolex\OneDrive\Desktop\Placements\Durga_Prasad_Kota_Resume.pdf"
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    MarkdownHeaderTextSplitter,
)

headers = [("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3")]

markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers)

headers_doc = markdown_splitter.split_text(md)

recursive_splitter = RecursiveCharacterTextSplitter(chunk_size=250, chunk_overlap=50)

chunks = recursive_splitter.split_documents(headers_doc)

print(chunks)
