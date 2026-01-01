import os
from langchain_community.embeddings import HuggingFaceEmbeddings  # Use free embeddings
from langchain_community.vectorstores import FAISS

def read_repo(path: str) -> str:
    """Read files from a repository"""
    contents = []
    for root, _, files in os.walk(path):
        for f in files:
            if f.endswith(".py"):
                with open(os.path.join(root, f)) as file:
                    contents.append(file.read())
    return "\n".join(contents)

def search_code(query: str, k: int = 5) -> str:
    """Semantic code search using vector index."""
    embeddings = HuggingFaceEmbeddings()
    db = FAISS.load_local(VECTOR_INDEX_PATH, embeddings)
    results = db.similarity_search(query, k=k)
    return "\n---\n".join([r.page_content for r in results])

def summarize_architecture(repo_path: str) -> str:
    """Generate a high-level architecture summary."""
    structure = []
    for root, dirs, files in os.walk(repo_path):
        level = root.replace(repo_path, "").count(os.sep)
        indent = " " * 2 * level
        structure.append(f"{indent}{os.path.basename(root)}/")
        for f in files:
            structure.append(f"{indent} {f}")
        return "\n".join(structure)




def refactor_suggestions(code_snippet: str) -> str:
    """Static refactoring heuristics (LLM will enhance this)."""
    suggestions = []
    if "try:" not in code_snippet:
        suggestions.append("Add proper exception handling")
    if "print(" in code_snippet:
        suggestions.append("Replace print statements with structured logging")
    if not suggestions:
        suggestions.append("Code structure looks reasonable")
    return "\n".join(suggestions)