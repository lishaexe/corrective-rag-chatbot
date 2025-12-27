\# 🤖 Corrective RAG Chatbot (Fully Local \& Free)



A \*\*Corrective Retrieval-Augmented Generation (RAG)\*\* chatbot that reduces hallucinations by \*\*evaluating document relevance\*\* and \*\*rewriting queries\*\* when retrieval quality is low.



This project runs \*\*completely locally\*\*, uses \*\*no paid APIs\*\*, and is ideal for learning, internships, and resume projects.



---



\## ✨ Key Features

\- 🔍 Document retrieval using FAISS (local vector search)

\- 🧠 Relevance grading before answer generation

\- 🔄 Automatic query rewriting when relevance is low

\- 🤖 Local LLM inference using Ollama (Llama 3)

\- 💬 Chat-style web interface built with Streamlit

\- 💰 Fully free and offline-friendly



---



\## 🧠 How Corrective RAG Works



1\. User asks a question  

2\. Relevant documents are retrieved  

3\. Retrieved documents are \*\*graded for relevance\*\*  

4\. If relevance is low → query is rewritten  

5\. Documents are re-retrieved  

6\. Final grounded answer is generated  



This reduces hallucinations compared to traditional RAG.



---



\## 🛠 Tech Stack

\- Python

\- LangChain

\- FAISS

\- SentenceTransformers

\- Ollama (Llama 3)

\- Streamlit



---



\## 🚀 How to Run Locally



\### 1️⃣ Install Ollama

Download from: https://ollama.com  

Then run:

```bash

ollama pull llama3



