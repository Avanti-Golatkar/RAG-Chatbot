<h1>RAG Chatbot (Retrieval-Augmented Generation)</h1>

<h2>Overview</h2>

This project implements a Retrieval-Augmented Generation (RAG) chatbot that answers user queries based strictly on the content of provided document. Instead of relying only on a language model’s general knowledge, the chatbot first retrieves the most relevant pieces of information from a document corpus and then generates an answer grounded in that retrieved context.

The chatbot runs completely locally, making it suitable for systems without a GPU. It uses:

* Local embeddings for semantic search
* A persistent vector database for efficient retrieval
* A lightweight local LLM for response generation

This ensures responses are context-aware, reproducible, and less prone to hallucination.

<hr>

<h2>What is RAG?</h2>

Retrieval-Augmented Generation combines two steps:

1. **Retrieval** – Find the most relevant chunks of text from a document collection using vector similarity search.
2. **Generation** – Pass those retrieved chunks to a language model and generate an answer strictly based on them.

This approach is especially useful for:

* Question answering over documents
* Knowledge-based chatbots
* Reducing hallucinations in LLM outputs

<hr>

<h2>Project Structure</h2>

```
RAG-Chatbot/
│
├── ingest.py          #Loads documents, splits them, creates embeddings, stores them in Chroma
├── chat.py            #Runs the interactive chatbot using the stored vector database
├── requirements.txt   #Python dependencies
├── vectorstore/       #Persisted Chroma vector database (auto-generated)
│   ├── chroma.sqlite3
│   ├── data_level0.bin
│   └── ...
```

<hr>

<h2>How the Chatbot Works</h2>

<h3>1. Document Ingestion (ingest.py)</h3>

* Loads raw documents
* Splits them into small, overlapping text chunks
* Converts each chunk into a vector embedding using a sentence transformer model
* Stores embeddings in a **Chroma vector database** on disk

This step only needs to be run once, unless the documents change.

<hr>

</h3>2. Chat Interface (chat.py)</h3>

* Loads the persisted Chroma vector database
* Converts the user query into an embedding
* Retrieves the top k most relevant document chunks
* Sends those chunks as context to a local LLM
* Generates an answer only using the retrieved context

The chatbot runs in a terminal-based interactive loop.

<hr>

<h2>Models & Tools Used</h2>

<h3>Embeddings</h3>

* **Model**: `sentence-transformers/all-MiniLM-L6-v2`
* Fast and CPU-friendly
* Used for semantic similarity search

<h3>Vector Database</h3>

* **Chroma** (local, persistent)
* Stores embeddings efficiently
* Enables fast nearest-neighbor search

<h3>Language Model</h3>

* **llama3** via Ollama
* Suitable for local RAG pipelines

<hr>

<h2>Requirements</h2>

* Python 3.10+
* Ollama installed and running
* At least 16 GB RAM recommended (CPU-only setup)

<hr>


<h2>Example Usage</h2>

```
You: What is the objective of the hackathon?
Bot: The objective of the hackathon is to...
```

If the answer is not present in the documents:

```
Bot: I don't know.
```

<hr>

<h2>Design Decisions</h2>

* **Chroma instead of cloud databases**: Faster local development, no network latency, easier evaluation.
* **Strict prompting**: Prevents hallucinations by forcing answers to rely only on retrieved context.

<hr>

<h2>Current Limitations</h2>

* Terminal-based interface only
* Performance depends on CPU speed
* Limited conversational memory (single-turn Q&A)

<hr>

<h2>Possible Improvements</h2>

* Add conversation memory
* Improve chunking strategy
* Add a web-based UI
* Switch to a more powerful model if GPU is available
* Lightweight LLM



