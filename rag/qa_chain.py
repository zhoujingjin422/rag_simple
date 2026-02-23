from langchain_openai import ChatOpenAI
from vectorstore.chroma_store import load_vector_store
from config import DEEPSEEK_API_KEY

def ask_question(query: str, k: int = 4):
    """
    基于向量存储回答用户问题
    
    Args:
        query: 用户问题
        k: 检索的文档数量
    
    Returns:
        回答内容
    """
    # 加载向量存储
    vectorstore = load_vector_store()
    
    # 检索相关文档
    docs = vectorstore.similarity_search(query, k=k)
    
    # 构建上下文
    context = "\n\n".join([f"文档 {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)])
    
    # 初始化LLM
    llm = ChatOpenAI(
        model="deepseek-chat",
        openai_api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com/v1",
        temperature=0.7,
        max_tokens=1024,
    )
    
    # 构建提示词
    prompt = f"""请基于以下提供的文档内容回答问题。如果文档中没有相关信息，请说明无法从提供的文档中找到答案。

文档内容：
{context}

问题：{query}

回答："""
    
    # 调用API
    response = llm.invoke(prompt)
    
    if hasattr(response, 'content'):
            return response.content
    else:
        return str(response)

# 使用示例
if __name__ == "__main__":
    answer = ask_question("您的数据库中有哪些信息？")
    print(answer)