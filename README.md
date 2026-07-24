# Lab 1: Document Indexing with ChromaDB 🚀

A beginner-friendly Python implementation demonstrating how to extract text from a 100-page product manual PDF, split it into semantic chunks, embed the text into numerical vectors, and index/search the content using **ChromaDB**, **LangChain**, and **pypdf**.

---

## 📌 Architecture & Workflow

```text
[ 100-Page PDF Manual ]
         │
      (pypdf)
         ▼
[ Extracted Page Text ]
         │
     (LangChain)
         ▼
[ Text Chunks (~1,000 chars) ]
         │
 (Default ONNX Embedding Model)
         ▼
[ ChromaDB Vector Store ] ◄── (Similarity Search Query) ── [ Top Matches ]
```

1. **PDF Processing (`pypdf`)**: Reads and parses binary PDF pages into structured text strings.
2. **Text Chunking (`LangChain`)**: Splits long document text into overlapping chunks (1,000 characters with 200 character overlap) to preserve semantic context across chunk boundaries.
3. **Vector Embeddings**: Converts text chunks into high-dimensional vector representations.
4. **Vector Database (`ChromaDB`)**: Persists vectors and page metadata to a local disk-backed Chroma database.
5. **Similarity Search**: Performs Cosine/L2 distance search to retrieve the most relevant sections for user queries.

---

## 📁 Repository Structure

```text
chromadb-lab1-indexing/
│
├── .gitignore              # Ignores vector DB binaries, PDFs, and virtual environments
├── create_sample_pdf.py    # Synthetic 100-page product manual generator
├── main.py                 # Main document loading, chunking, indexing & search script
├── requirements.txt        # Required Python packages
└── README.md               # Project documentation
```

---

## 🛠️ Prerequisites & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/chromadb-lab1-indexing.git
cd chromadb-lab1-indexing
```

### 2. Create & Activate a Virtual Environment
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\activate

# Linux / macOS
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Quick Start Guide

### Step 1: Generate the Sample PDF Manual
```bash
python create_sample_pdf.py
```
*Creates a 100-page synthetic `sample_product_manual.pdf` for testing.*

### Step 2: Index and Search Document
```bash
python main.py
```

### Sample Terminal Output:
```text
[1/5] Reading PDF document: 'sample_product_manual.pdf' using pypdf...
-> Successfully loaded 100 pages using pypdf.

[2/5] Splitting document text into smaller chunks using LangChain...
-> Total chunks created: 100

[3/5] Initializing persistent ChromaDB vector store...
-> Indexing complete! Document chunks successfully stored in ChromaDB.

[4/5] Performing Similarity Search Query...
-> Search Query: 'How do I reset the device when an error occurs?'

[5/5] Top Matching Results from ChromaDB:
============================================================

Match 1 (Page 81, Cosine Distance: 0.6235):
Content: Operational Status Code: ERR-281 indicates sensor timeout.
To reset the device, press and hold the power button for 10 seconds until the LED flashes blue.
```

---

## 🔧 Technologies Used

- [Python 3.10+](https://www.python.org/)
- [pypdf](https://pypdf.readthedocs.io/) - Fast PDF text extraction
- [LangChain](https://www.langchain.com/) - Text chunking utilities
- [ChromaDB](https://www.trychroma.com/) - Open-source embedding database

---

## 📜 License

Distributed under the MIT License.
