\# Reducate AI Assistant



An offline, privacy-focused AI assistant that answers questions from a public PDF document using a locally running Small Language Model (SLM), semantic search, and evidence-based retrieval.



\## Project Overview



This project demonstrates how universities can use on-device AI for document-based question answering while keeping document processing and answer generation on the user's computer.



\### Key Features



\- Runs locally using Ollama.

\- Uses Qwen 2.5 (1.5B parameters).

\- Retrieves relevant passages using FAISS.

\- Uses BGE-base-en-v1.5 for semantic embeddings.

\- Answers questions from the Stanford AI Index Report 2025.

\- Displays retrieved passages and source page references.

\- Includes an evidence-verification step to reduce unsupported answers.

\- Provides an interactive Streamlit interface.



\## Technology Stack



\- Python 3.11

\- Ollama

\- Qwen 2.5 (1.5B)

\- Sentence Transformers

\- BGE-base-en-v1.5

\- FAISS

\- Streamlit

\- Pandas

\- PyPDF

\- psutil



\## Project Structure



```text

Reducate\_AI\_Assistant/

├── app.py

├── requirements.txt

├── .gitignore

├── README.md

├── documents/

│   └── hai\_ai\_index\_report\_2025.pdf

├── src/

│   ├── assistant.py

│   ├── chunker.py

│   ├── pdf\_processor.py

│   ├── retriever.py

│   └── search\_test.py

├── evaluation/

│   ├── check\_retrieval.py

│   ├── evaluate.py

│   ├── fill\_answer\_key.py

│   └── questions.csv

├── results/

│   ├── chunks.json

│   ├── metadata.json

│   ├── faiss.index

│   └── evaluation\_results.csv

└── university\_research/

&#x20;   ├── calculate\_scores.py

&#x20;   ├── evidence\_register.csv

&#x20;   ├── final\_university\_ranking.csv

&#x20;   ├── research\_sources.txt

&#x20;   ├── scoring\_methodology.txt

&#x20;   ├── top5\_justification.txt

&#x20;   ├── university\_scoring.csv

&#x20;   └── university\_scoring\_backup.csv

```



\## Installation and Setup



\### Requirements



\- Windows, Linux, or macOS

\- Python 3.11

\- Ollama

\- Internet connection for initial model and embedding downloads



\### Step 1: Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd Reducate\_AI\_Assistant

```



\### Step 2: Create a virtual environment



On Windows:



```bash

py -3.11 -m venv venv

venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\### Step 3: Install and download the local language model



Install Ollama from https://ollama.com/



Download the model:



```bash

ollama pull qwen2.5:1.5b

```



Ensure Ollama is running before starting the application.



\### Step 4: Prepare the document index



Run these commands from the project root directory:



```bash

py src/pdf\_processor.py

py src/chunker.py

py src/retriever.py

```



The chunking script extracts PDF text and creates chunks. The retrieval script downloads or loads the BGE embedding model and creates the FAISS index.



The embedding model is downloaded automatically during its first use.



\### Step 5: Start the application



```bash

streamlit run app.py

```



Open the local Streamlit URL displayed in the terminal, usually:



`http://localhost:8501`



\*\*Note:\*\* The first-time setup may take longer than 10 minutes because of package installation, model downloads, and document indexing. Subsequent launches are faster when the required models and index are already available.



\## Evaluation



The system was evaluated using 25 questions:



\- 10 easy questions

\- 10 hard questions

\- 5 unanswerable questions



\### Recorded Evaluation Results



| Metric | Result |

|---|---:|

| Total questions | 25 |

| Overall manual score | 88% |

| Answerable question score | 85% |

| Correct refusals for unanswerable questions | 5/5 |

| Average response time | 31.12 seconds |



These results are from the recorded evaluation run. They are not a guarantee of performance on other documents or hardware.



The evaluation also compared the assistant before and after adding an evidence-verification step. The verification step improved refusal performance on unanswerable questions, with increased response latency.



\## Privacy and On-Device AI



The language model runs locally through Ollama. Document retrieval and answer generation are performed on the user's computer instead of using a paid cloud LLM API.



Internet access is needed initially to install dependencies and download the language and embedding models. Once downloaded, the assistant can operate locally, provided the required models and files are available.



\## University Research



The university research module compares 25 Indian private and deemed-to-be institutions using six weighted criteria:



1\. AI research and academic programmes

2\. Digital infrastructure

3\. Industry partnerships and innovation

4\. Placements and career development

5\. Campus scale and student reach

6\. Public evidence quality



The scores are preliminary desk-research estimates based on collected public information. They are not official university rankings or independently audited AI-readiness assessments.



\## Limitations



\- The assistant is currently designed around one PDF document.

\- Response time depends on hardware and model availability.

\- Retrieval and answer quality depend on the document and selected passages.

\- University scores require further verification using updated public evidence.

\- The evaluation uses a manually scored question set.



\## Future Improvements



\- Support multiple PDF documents.

\- Improve retrieval accuracy.

\- Reduce response latency.

\- Add multilingual question answering.

\- Improve automated hallucination evaluation.

\- Expand university research using verified public datasets.



\## Author



\*\*Mohit Dinesh Sonawane\*\*  

Computer Engineering Student  

AI and Data Science Project – Reducate AI Assistant



