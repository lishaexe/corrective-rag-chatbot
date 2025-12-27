# ================================
# Corrective RAG (Fully Free, Local)
# Using Ollama + FAISS
# ================================

from langchain_community.llms import Ollama
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

# -----------------------------
# 1. Load local LLM (Ollama)
# -----------------------------
llm = Ollama(model="llama3")

# -----------------------------
# 2. Load document
# -----------------------------
with open("documents/sample.txt", "r", encoding="utf-8") as f:
    text = f.read()

documents = [Document(page_content=text)]

# -----------------------------
# 3. Split document into chunks
# -----------------------------
splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

# -----------------------------
# 4. Create vector store (FAISS)
# -----------------------------
embeddings = SentenceTransformerEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# -----------------------------
# 5. Relevance grading (Corrective step)
# -----------------------------
def is_relevant(doc_text, question):
    prompt = f"""
Question: {question}
Document: {doc_text}

Is this document relevant to the question?
Answer only YES or NO.
"""
    response = llm.invoke(prompt)
    return "YES" in response.upper()

# -----------------------------
# 6. Rewrite query if needed
# -----------------------------
def rewrite_question(question):
    prompt = f"""
Rewrite this question to improve document retrieval:

{question}
"""
    return llm.invoke(prompt)

# -----------------------------
# 7. Generate final answer
# -----------------------------
def generate_answer(question, docs):
    context = "\n\n".join(d.page_content for d in docs)

    prompt = f"""
Use the following context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""
    return llm.invoke(prompt)

# -----------------------------
# 8. Corrective RAG pipeline
# -----------------------------
def corrective_rag(question):
    # First retrieval
    docs = retriever.invoke(question)

    relevant_docs = []
    needs_correction = False

    for d in docs:
        if is_relevant(d.page_content, question):
            relevant_docs.append(d)
        else:
            needs_correction = True

    # If relevance is low, rewrite question and retrieve again
    if needs_correction or not relevant_docs:
        print("⚠️ Low relevance detected. Rewriting question...\n")
        question = rewrite_question(question)
        relevant_docs = retriever.invoke(question)

    # Generate final answer
    return generate_answer(question, relevant_docs)

# -----------------------------
# 9. Run from CMD
# -----------------------------
if __name__ == "__main__":
    user_question = input("Ask a question: ")
    final_answer = corrective_rag(user_question)

    print("\n✅ Final Answer:\n")
    print(final_answer)
