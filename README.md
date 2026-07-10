# 🎓 University-RAG: Multimodal Retrieval-Augmented Generation for University Lecture Slides

## 📌 Overview

University-RAG is a multimodal Retrieval-Augmented Generation (RAG) chatbot developed to answer questions from university lecture slides. Unlike traditional RAG systems that only retrieve text, this project also understands diagrams, flowcharts, architectures, tables, and educational illustrations using computer vision and Google's Gemini Vision model.

The system combines textual and visual knowledge to generate more accurate and context-aware answers for students.

---

## ✨ Features

- 📄 Extracts text from PDF lecture slides
- 🖼️ Renders PDF pages into images
- 👁️ Detects diagram-heavy slides using OpenCV
- 🔍 Applies OCR filtering
- 🤖 Uses Gemini Vision to describe educational diagrams
- 📚 Combines text and visual descriptions
- ✂️ Splits documents using Recursive Character Text Splitter
- 🧠 Generates embeddings using BAAI BGE Small Embedding Model
- ⚡ Stores embeddings in FAISS Vector Database
- 💬 Interactive Streamlit chatbot
- 🎯 Retrieves the most relevant lecture content using Similarity Search

---

# 🏗 System Architecture

```
                University Lecture PDFs
                         │
                         ▼
               PDF Processing (PyMuPDF)
                ┌───────────────┐
                │               │
                ▼               ▼
        Extract Text      Render Images
                │               │
                │               ▼
                │       OpenCV Analysis
                │               │
                │      Diagram Filter
                │               │
                │        Diagram Slide?
                │        /           \
                │      No             Yes
                │      │               │
                │      │         OCR Check
                │      │               │
                │      │         Gemini Vision
                │      │               │
                │      │      Visual Description
                │      │               │
                └──────┴───────┬───────┘
                               ▼
                     Merge Text + Vision Docs
                               │
                               ▼
                 Recursive Character Splitter
                               │
                               ▼
                    BGE Small Embeddings
                               │
                               ▼
                         FAISS Vector DB
                               │
                               ▼
                         Streamlit Chatbot
                               │
                               ▼
                        User Question
                               │
                               ▼
                    Similarity Search
                               │
                               ▼
                  Retrieved Text + Diagrams
                               │
                               ▼
                       Gemini LLM Answer
```

---

# 📂 Project Structure

```
University-RAG/
│
├── app.py
├── ingest.py
├── config.py
├── pdf_processor.py
├── image_processor.py
├── visual_filter.py
├── diagram_filter.py
├── cv_filter.py
├── ocr_filter.py
├── utils.py
├── requirements.txt
├── data/
├── vectorstore/
├── cache/
└── README.md
```

---

# ⚙️ Technologies Used

- Python
- Streamlit
- LangChain
- FAISS
- HuggingFace Embeddings
- Google Gemini Vision
- OpenCV
- EasyOCR
- PyMuPDF
- Pillow

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/SunilaTahir/University-RAG.git
```

Go to project directory

```bash
cd University-RAG
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Create Vector Database

```bash
python ingest.py
```

Run the application

```bash
streamlit run app.py
```

---

# 📖 Workflow

1. Read lecture PDFs
2. Extract text
3. Render PDF pages as images
4. Detect diagrams using OpenCV
5. Filter diagram slides
6. Apply OCR filtering
7. Generate visual descriptions using Gemini Vision
8. Merge text and visual information
9. Split documents into chunks
10. Generate embeddings
11. Store embeddings in FAISS
12. Retrieve relevant chunks using Similarity Search
13. Generate final answer using Gemini

---

# 🎯 Embedding Model

This project uses:

**BAAI/bge-small-en-v1.5**

Reasons for selecting this model:

- Lightweight
- Fast
- High semantic retrieval accuracy
- Open-source
- Optimized for Retrieval-Augmented Generation (RAG)
- Suitable for educational datasets

---

# 🔎 Retrieval Method

The chatbot uses **Similarity Search** over the FAISS vector database.

Advantages:

- Fast retrieval
- Semantic understanding
- Better than keyword matching
- Retrieves both text and visual descriptions

---

# 📸 Sample Query

**Question**

> Explain the NLP architecture shown in the lecture.

**Retrieved Information**

- Lecture text
- Diagram description generated by Gemini Vision

**Generated Answer**

A complete explanation combining textual concepts and visual architecture.

---

# 👩‍💻 Developer

**Sunila Tahir**

BS Artificial Intelligence

Shifa Tameer-e-Millat University (STMU)

Islamabad, Pakistan

---

# 📜 License

This project is developed for educational and research purposes.
