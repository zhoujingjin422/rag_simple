from langchain_core.documents import Document
from pypdf import PdfReader
from docx import Document as DocxDocument
import xml.etree.ElementTree as ET
import os
import pypandoc
from langchain_community.document_loaders import UnstructuredXMLLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders import PyPDFLoader
def load_file(file_path: str):
    """
    根据文件类型自动解析，返回 LangChain Document[]
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return load_pdf(file_path)

    elif ext == ".docx":
        return load_docx(file_path)
    elif ext == ".doc":
        return load_doc(file_path)  # ⭐ 新增
    elif ext == ".xml":
        return load_xml(file_path)

    elif ext == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(f"不支持的文件类型: {ext}")


# ========== PDF ==========
def load_pdf(file_path):
    reader = PdfReader(file_path)
    docs = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            docs.append(Document(page_content=text))

    return docs
# def load_pdf(file_path):
#     loader = PyPDFLoader(file_path)
#     docs = loader.load()

#     # 给每个chunk加metadata
#     for doc in docs:
#         doc.metadata["file"] = file_path
#         doc.metadata["source"] = "pdf"

#     return docs

# ========== DOCX ==========
def load_docx(file_path):
    doc = DocxDocument(file_path)
    text = "\n".join([p.text for p in doc.paragraphs])
    return [Document(page_content=text)]

# ========== DOC（自动转 DOCX）==========
def load_doc(file_path):
    """
    doc → docx → 再解析
    """
    new_path = file_path + ".docx"

    try:
        pypandoc.convert_file(file_path, "docx", outputfile=new_path)
    except Exception as e:
        raise RuntimeError(f"doc 转 docx 失败: {e}")

    return load_docx(new_path)
# def load_docx(file_path):
#     loader = Docx2txtLoader(file_path)
#     docs = loader.load()

#     for doc in docs:
#         doc.metadata["file"] = file_path
#         doc.metadata["source"] = "docx"

#     return docs

# ========== XML ==========
def load_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    texts = []
    for elem in root.iter():
        if elem.text and elem.text.strip():
            texts.append(elem.text.strip())

    return [Document(page_content="\n".join(texts))]
# def load_xml(file_path):
#     loader = UnstructuredXMLLoader(file_path)
#     docs = loader.load()

#     for doc in docs:
#         doc.metadata["file"] = file_path
#         doc.metadata["source"] = "xml"

#     return docs

# ========== TXT ==========
def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return [Document(page_content=text)]