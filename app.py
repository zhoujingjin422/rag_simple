from fastapi import FastAPI, UploadFile,File
from typing import List
import shutil
from loaders.file_loader import load_file
from embedding.embedder import split_docs
from vectorstore.chroma_store import create_vector_store
from rag.qa_chain import ask_question
import os
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中要限制
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/upload_files")
async def upload_files(files: List[UploadFile] = File(...,description="批量上传文件，支持PDF、TXT等格式")):
    """
    批量上传文件接口
    
    - **files**: 选择多个文件（可以按住Ctrl多选）
    """
    all_docs = []

    os.makedirs("data", exist_ok=True)

    for file in files:
        # 检查文件类型
        if not file.filename:
            continue
        file_path = f"./data/{file.filename}"

        # 保存文件
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # 解析文件
        docs = load_file(file_path)
        all_docs.extend(docs)

    # 切分
    chunks = split_docs(all_docs)

    # 入向量库
    create_vector_store(chunks)

    return {
        "msg": "批量上传成功",
        "file_count": len(files),
        "doc_count": len(all_docs)
    }
@app.post("/upload_file")
async def upload_file(file: UploadFile):

    file_path = f"./data/{file.filename}"
    UPLOAD_DIR = "data"
    os.makedirs(UPLOAD_DIR, exist_ok=True)  # 如果不存在就创建
    # 保存文件
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 自动解析
    docs = load_file(file_path)

    # 切分
    chunks = split_docs(docs)

    # 向量化
    create_vector_store(chunks)

    return {"msg": "上传并处理成功"}
# @app.post("/upload_pdf")
# async def upload_pdf(file: UploadFile):
#     path = f"data/{file.filename}"
#     UPLOAD_DIR = "data"
#     os.makedirs(UPLOAD_DIR, exist_ok=True)  # 如果不存在就创建
#     with open(path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     docs = load_pdf(path)
#     chunks = splite_docs(docs)
#     create_vector_store(chunks)

#     return {"msg": "PDF processed"}


@app.get("/ask")
def ask(q: str):
    result = ask_question(q)
    return {"answer": result}