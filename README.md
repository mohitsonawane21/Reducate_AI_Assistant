# Reducate AI Assistant

### Offline | Privacy-Focused | Evidence-Based Document Question Answering

An offline AI-powered document assistant that answers questions from PDF documents using a locally running Small Language Model (SLM), semantic search, and evidence-based retrieval.

**GitHub Repository:** [Reducate AI Assistant](https://github.com/mohitsonawane21/Reducate_AI_Assistant)

---

## 1. Project Overview

Reducate AI Assistant demonstrates how universities can use on-device AI to retrieve information from large documents while keeping document processing and answer generation on the user's computer.

The system uses a local language model to generate answers from retrieved document passages and provides supporting page references for verification.

## 2. Key Features

- Local AI inference using Ollama.
- Qwen 2.5 with 1.5 billion parameters.
- Semantic search using BGE-base-en-v1.5.
- FAISS vector database for efficient retrieval.
- PDF document processing and text extraction.
- Evidence-based answers with source page references.
- Evidence-verification step to reduce unsupported answers.
- Interactive Streamlit web interface.
- Evaluation using 25 test questions.

## 3. System Architecture

The application follows this workflow:

**PDF Document → Text Extraction → Text Chunking → Embeddings → FAISS Retrieval → Evidence Verification → Local LLM → Answer with Sources**

### Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Local AI Runtime | Ollama |
| Language Model | Qwen 2.5 (1.5B) |
| Embedding Model | BGE-base-en-v1.5 |
| Vector Database | FAISS |
| PDF Processing | PyPDF |
| User Interface | Streamlit |
| Data Processing | Pandas |
| System Monitoring | psutil |

## 4. Project Structure

```text
Reducate_AI_Assistant/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── Project_Note_Mohit_Sonawane.pdf
│
├── documents/
│   └── hai_ai_index_report_2025.pdf
│
├── src/
│   ├── assistant.py
│   ├── chunker.py
│   ├── pdf_processor.py
│   ├── retriever.py
│   └── search_test.py
│
├── evaluation/
│   ├── check_retrieval.py
│   ├── evaluate.py
│   ├── fill_answer_key.py
│   └── questions.csv
│
├── results/
│   ├── chunks.json
│   ├── metadata.json
│   ├── faiss.index
│   └── evaluation_results.csv
│
└── university_research/
    ├── calculate_scores.py
    ├── evidence_register.csv
    ├── final_university_ranking.csv
    ├── research_sources.txt
    ├── scoring_methodology.txt
    ├── top5_justification.txt
    ├── university_scoring.csv
    └── university_scoring_backup.csv
```

## 5. Installation and Setup

### Requirements

- Windows, Linux, or macOS
- Python 3.11
- Ollama
- Internet connection for initial dependency and model downloads

### Step 1: Clone the repository

```bash
git clone https://github.com/mohitsonawane21/Reducate_AI_Assistant.git
cd Reducate_AI_Assistant
```

### Step 2: Create a virtual environment

For Windows:

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Step 3: Install and configure Ollama

Download Ollama from:

https://ollama.com/

Download the local language model:

```bash
ollama pull qwen2.5:1.5b
```

Ensure Ollama is running before launching the application.

### Step 4: Prepare the document index

Run these commands from the project root:

```bash
py src/pdf_processor.py
py src/chunker.py
py src/retriever.py
```

These scripts extract PDF text, create text chunks, generate semantic embeddings, and build the FAISS index.

The embedding model is downloaded automatically during its first use.

### Step 5: Launch the application

```bash
py -3.11 -m streamlit run app.py
```

Open the local URL displayed in the terminal:

```text
http://localhost:8501
```

**Setup note:** The first installation can take longer than 10 minutes because of dependency installation, model downloads, and indexing. Subsequent launches are faster when dependencies, models, and the index are already available.

## 6. Document Used

**Stanford AI Index Report 2025**

- Source: Stanford Institute for Human-Centered Artificial Intelligence.
- Document length: 457 PDF pages.
- Purpose: Demonstrate document-based question answering and evidence retrieval.

## 7. Evaluation and Performance

The system was evaluated using 25 questions:

- 10 Easy questions
- 10 Hard questions
- 5 Unanswerable questions

### Recorded Evaluation Results

| Evaluation Metric | Result |
|---|---:|
| Total Questions | 25 |
| Overall Manual Score | 88% |
| Answerable Question Score | 85% |
| Correct Unanswerable Refusals | 5/5 |
| Average Response Time | 31.12 seconds |

The evaluation compared the assistant before and after adding an evidence-verification step.

The verification step improved refusal performance on unanswerable questions, although it increased response latency.

These are results from the recorded evaluation run, not guaranteed performance on other documents or hardware.

Detailed results are available in:

`results/evaluation_results.csv`

## 8. Privacy and On-Device AI

The application uses Ollama to run the language model locally.

Document retrieval and answer generation take place on the user's computer instead of relying on a paid cloud LLM API.

Internet access is required initially to download dependencies and models. Once these are available, the assistant can operate locally.

## 9. University Research Module

The project also includes a comparative research module covering 25 Indian private and deemed-to-be institutions.

Universities are assessed using six weighted criteria:

1. AI Research and Academic Programmes – 30%
2. Digital Infrastructure – 20%
3. Industry Partnerships and Innovation – 20%
4. Placements and Career Development – 15%
5. Campus Scale and Student Reach – 10%
6. Public Evidence Quality – 5%

The scores are preliminary desk-research estimates based on collected public information. They are not official university rankings or independently audited AI-readiness assessments.

Research files are available in the `university_research/` directory.

## 10. Limitations

- Currently designed around one PDF document.
- Response time depends on hardware and model availability.
- Answer quality depends on document content and retrieved passages.
- University scores require further verification using updated public evidence.
- Evaluation includes manually scored questions.

## 11. Future Improvements

- Support multiple PDF documents.
- Improve retrieval accuracy.
- Reduce response latency.
- Add multilingual question answering.
- Improve automated hallucination evaluation.
- Expand university research using verified public datasets.

## 12. Author

**Mohit Dinesh Sonawane**

Computer Engineering Student

AI and Data Science Project – Reducate AI Assistant

---

*Developed as a practical project demonstrating offline AI, document intelligence, semantic retrieval, and evidence-based question answering.*
