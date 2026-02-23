from langchain_text_splitters import RecursiveCharacterTextSplitter
# def split_docs(documents):
#     splitter = RecursiveCharacterTextSplitter(
#         chunk_size=1000,
#         chunk_overlap=200
#     )
#     return splitter.split_documents(documents)
def split_docs(documents):
    """
    中文优化的文本切分
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=80,

        # 中文优化分隔符（非常重要）
        separators=[
            "\n\n",
            "\n",
            "。",
            "！",
            "？",
            ". ",
            " "
        ]
    )

    return text_splitter.split_documents(documents)