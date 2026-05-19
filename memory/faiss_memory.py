from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings
from langchain_core.documents import Document

# Create fake embedding model
embedding_model = FakeEmbeddings(size=128)

# Initialize FAISS vector database
vector_db = FAISS.from_documents(
    [Document(page_content="Initial Memory")],
    embedding_model
)

# Store memory
def store_memory(text):

    doc = Document(page_content=text)

    vector_db.add_documents([doc])


# Retrieve memory
def retrieve_memory(query):

    results = vector_db.similarity_search(query, k=2)

    return [doc.page_content for doc in results]