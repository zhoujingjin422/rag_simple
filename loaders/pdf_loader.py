from langchain_community.document_loaders import PyPDFLoader
# 加载pdf文件
def load_pdf(file_path:str):
    loader = PyPDFLoader(file_path)
    docment = loader.load()
    return docment