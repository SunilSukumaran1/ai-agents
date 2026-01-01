import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings  # Use free embeddings
from openai import files


class RepoVectorIndex:
    def __init__(self, repo_path: str, index_path: str = "faiss_index"):
        self.repo_path = repo_path
        self.index_path = index_path
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")    


    def _load_files(self):
        documents = []
        for root, _, files in os.walk(self.repo_path):
            for file in files:
                if file.endswith((".py", ".md")):
                    with open(os.path.join(root, file), encoding="utf-8") as f:
                        documents.append(f.read())
        return documents

    def build(self):
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        texts = splitter.create_documents(self._load_files())
        vectorstore = FAISS.from_documents(texts, self.embeddings)
        vectorstore.save_local(self.index_path)

    def load(self):
        return FAISS.load_local(self.index_path, self.embeddings)