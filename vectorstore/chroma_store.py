from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from config import CHROMA_DB_DIR, DEEPSEEK_API_KEY, EMBEDDING_MODEL
import logging
from langchain_community.embeddings import HuggingFaceEmbeddings
def get_embeddings():
    """获取本地 embeddings 模型"""
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        model_kwargs={"device": "cpu"},  # 有GPU改为cuda
        encode_kwargs={"normalize_embeddings": True}
    )

def create_vector_store(chunks):
    try:
        """
        创建向量存储
        Args:
            chunks: 文本块列表
        """
        # 获取 embeddings 模型
        embeddings = get_embeddings()

        vectorstore = Chroma.from_documents(
            chunks,
            embeddings,
            persist_directory=CHROMA_DB_DIR
        )

        vectorstore.persist()
        return vectorstore
    except Exception as e:
        logging.exception("Failed creating vector store: %s", e)
        raise


def load_vector_store():
    """
    加载向量存储
    """
    embeddings = get_embeddings()

    return Chroma(
        persist_directory=CHROMA_DB_DIR,
        embedding_function=embeddings
    )
