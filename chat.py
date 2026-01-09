from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama

DB_PATH = "vectorstore"

def chat():
    print("Loading vector store...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    llm = Ollama(model="llama3")

    print("\nHackBattle Chatbot (type 'exit' to quit)\n")

    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break

        docs = vectorstore.similarity_search(query, k=3)

        context = "\n\n".join(doc.page_content for doc in docs)

        prompt = f"""
You are a helpful assistant.
Answer the question strictly using the context below.
If the answer is not present, say you don't know.

Context:
{context}

Question:
{query}
"""

        response = llm.invoke(prompt)
        print(f"\nBot: {response}\n")

if __name__ == "__main__":
    chat()
