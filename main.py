"""
Lab 1: Document Indexing with ChromaDB
--------------------------------------
Objective: Load a 100-page product manual PDF using pypdf, split it into chunks
using LangChain, store embeddings in ChromaDB, and perform similarity search.

Libraries: pypdf, langchain, chromadb
"""

import os
from pypdf import PdfReader
import chromadb

# Flexible import for LangChain RecursiveCharacterTextSplitter
try:
    from langchain.text_splitter import RecursiveCharacterTextSplitter
except ImportError:
    try:
        from langchain_text_splitters import RecursiveCharacterTextSplitter
    except ImportError:
        # Fallback text splitter if langchain splitter package is not present
        class RecursiveCharacterTextSplitter:
            def __init__(self, chunk_size=1000, chunk_overlap=200, length_function=len):
                self.chunk_size = chunk_size
                self.chunk_overlap = chunk_overlap

            def split_text(self, text):
                chunks = []
                start = 0
                step = self.chunk_size - self.chunk_overlap
                while start < len(text):
                    chunks.append(text[start : start + self.chunk_size])
                    start += step
                return chunks



def main():
    # ---------------------------------------------------------
    # STEP 1: Define File Paths & Configurations
    # ---------------------------------------------------------
    pdf_path = "sample_product_manual.pdf"
    chroma_db_dir = "./chroma_db"
    collection_name = "product_manual_docs"

    if not os.path.exists(pdf_path):
        print(f"ERROR: PDF file '{pdf_path}' not found!")
        print("Please run `python create_sample_pdf.py` to generate a 100-page test PDF first.")
        return

    # ---------------------------------------------------------
    # STEP 2: Read PDF Document using pypdf directly
    # ---------------------------------------------------------
    print(f"\n[1/5] Reading PDF document: '{pdf_path}' using pypdf...")
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"-> Successfully loaded {total_pages} pages using pypdf.")

    # Extract text per page
    raw_documents = []
    for idx, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            raw_documents.append({"text": text, "page": idx})

    print(f"-> Extracted text from {len(raw_documents)} pages.")
    print(f"-> Page 1 preview:\n   \"{raw_documents[0]['text'][:150]}...\"")

    # ---------------------------------------------------------
    # STEP 3: Split Text into Chunks using LangChain
    # ---------------------------------------------------------
    print("\n[2/5] Splitting document text into smaller chunks using LangChain...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    documents_to_add = []
    ids = []
    metadatas = []

    chunk_counter = 0
    for doc in raw_documents:
        chunks = text_splitter.split_text(doc["text"])
        for chunk_idx, chunk in enumerate(chunks):
            chunk_counter += 1
            documents_to_add.append(chunk)
            ids.append(f"doc_p{doc['page']}_c{chunk_idx}_{chunk_counter}")
            metadatas.append({"page": doc["page"], "chunk_index": chunk_idx})

    print(f"-> Total chunks created: {len(documents_to_add)}")

    # ---------------------------------------------------------
    # STEP 4: Store Chunks & Create Embeddings in ChromaDB
    # ---------------------------------------------------------
    print("\n[3/5] Initializing persistent ChromaDB vector store...")
    client = chromadb.PersistentClient(path=chroma_db_dir)

    # Get or create collection
    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )

    print("-> Indexing text chunks into ChromaDB...")
    # ChromaDB automatically handles embeddings using its default embedding function
    collection.add(
        documents=documents_to_add,
        ids=ids,
        metadatas=metadatas
    )
    print("-> Indexing complete! Document chunks successfully stored in ChromaDB.")

    # ---------------------------------------------------------
    # STEP 5: Perform Similarity Search
    # ---------------------------------------------------------
    print("\n[4/5] Performing Similarity Search Query...")
    query = "How do I reset the device when an error occurs?"
    print(f"-> Search Query: '{query}'")

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    print("\n[5/5] Top Matching Results from ChromaDB:")
    print("=" * 60)
    for idx in range(len(results['documents'][0])):
        doc_text = results['documents'][0][idx]
        metadata = results['metadatas'][0][idx]
        distance = results['distances'][0][idx]
        
        print(f"\nMatch {idx + 1} (Page {metadata.get('page')}, Cosine Distance: {distance:.4f}):")
        print(f"Content: {doc_text.strip()}")
        print("-" * 60)


if __name__ == "__main__":
    main()

