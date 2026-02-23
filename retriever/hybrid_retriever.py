# from langchain_community.retrievers import BM25Retriever
# from langchain_community.vectorstores import Chroma
# from vectorstore.chroma_store import get_embeddings
# from langchain_community.retrievers import EnsembleRetriever
# CHROMA_DB_DIR = "./chroma_db"


# def get_hybrid_retriever():
#     """
#     BM25 + 向量混合检索
#     """

#     # ========= 1️⃣ 加载向量库 =========
#     vectorstore = Chroma(
#         persist_directory=CHROMA_DB_DIR,
#         embedding_function=get_embeddings()
#     )

#     vector_retriever = vectorstore.as_retriever(
#         search_kwargs={"k": 5}
#     )

#     # ========= 2️⃣ 获取全部文档（给BM25）=========
#     docs = vectorstore.get()

#     texts = docs["documents"]
#     metadatas = docs["metadatas"]

#     from langchain_core.documents import Document

#     documents = [
#         Document(page_content=t, metadata=m)
#         for t, m in zip(texts, metadatas)
#     ]

#     # ========= 3️⃣ BM25 =========
#     bm25_retriever = BM25Retriever.from_documents(documents)
#     bm25_retriever.k = 5

#     # ========= 4️⃣ 融合 =========
#     hybrid = EnsembleRetriever(
#         retrievers=[bm25_retriever, vector_retriever],
#         weights=[0.4, 0.6]  # 推荐权重
#     )

#     return hybrid