# 🚀 Agentic Pipeline for GitHub Sprint Analysis

## 📌 Overview

This project implements an **Agentic AI Pipeline** for analyzing software development sprints using GitHub data.

The system leverages:

* 📊 Data ingestion from GitHub repositories
* 🧠 Multi-agent reasoning using LLMs
* 🔍 Retrieval-Augmented Generation (RAG)
* 📈 Evaluation metrics

👉 The goal is to **predict sprint risks, explain issues, and recommend improvements** using an intelligent AI system.

---

## 🧠 System Architecture

```
GitHub Repo
   ↓
Local Ingestion (Hybrid: Git + API)
   ↓
Sprint Processing
   ↓
Document Generation
   ↓
ChromaDB (Vector Database)
   ↓
Agentic Pipeline:
   → Analyzer Agent
   → Risk Agent (LLM)
   → Recommendation Agent (LLM)
   → Explanation Agent (LLM)
   ↓
RAG (Retrieve Similar Past Sprints)
   ↓
Final Output (Risk + Insights + Actions)
```

---

## ⚙️ Pipeline Components

### 🔷 1. Data Ingestion

Script: `scripts/ingest_local.py`

* Extracts:

  * Commits (local Git)
  * Issues (GitHub API)
  * Pull Requests (GitHub API)
* Supports hybrid ingestion (local + API)

📁 Output:

```
data/raw/
data/processed/
data/Mintplex-Labs_anything-llm_sprints.json
```

---

### 🔷 2. Sprint Processing

* Groups data into **time-based sprints**
* Computes metrics:

  * Commit count
  * Issue count
  * PR count
  * Activity patterns

📁 Output:

```
*_sprints.json
```

---

### 🔷 3. Document Generation

* Converts sprint data into text documents
* Used for retrieval (RAG)

📁 Output:

```
*_documents.json
*_chroma_documents.json
```

---

### 🔷 4. Vector Database (ChromaDB)

File: `rag_setup.py`

* Converts documents → embeddings
* Stores in ChromaDB for similarity search

📦 Tech:

* `chromadb`
* `sentence-transformers`

---

### 🔷 5. Agentic Pipeline (Core AI System)

---

#### 🟢 Analyzer Agent (`analyzer.py`)

* Input: Sprint JSON
* Output: Structured summary

Example:

```
Sprint Summary:
- Commits: 46
- Issues: 46
- PRs: 28
```

---

#### 🔴 Risk Agent (`risk_agent.py`)

* Uses LLM (Llama3 via Ollama)
* Predicts:

  * Sprint risk (Yes/No)
  * Reasons
  * Key risk factors

---

#### 🟡 Recommendation Agent (`recommendation_agent.py`)

* Suggests actionable improvements
* Example:

  * Improve PR reviews
  * Track issues properly

---

#### 🔵 Explanation Agent (`explanation_agent.py`)

* Combines all outputs
* Generates final human-readable report

---

### 🔷 6. RAG (Retrieval-Augmented Generation)

File: `rag_agent.py`

* Retrieves similar past sprints from ChromaDB
* Enhances LLM reasoning with historical context

Example:

```
"This sprint is similar to a past sprint that failed due to low PR activity"
```

---

### 🔷 7. Evaluation Framework

Files:

* `evaluation.py`
* `metrics.py`
* `utils.py`

Metrics used:

* Accuracy
* Precision
* Recall
* F1-score

👉 Compares LLM predictions with rule-based ground truth

---

## 📂 Project Structure

```
repo-sprint/
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── *_sprints.json
│   ├── *_documents.json
│   └── *_chroma_documents.json
│
├── scripts/
│   ├── ingest_local.py
│
├── analyzer.py
├── risk_agent.py
├── recommendation_agent.py
├── explanation_agent.py
├── rag_setup.py
├── rag_agent.py
├── evaluation.py
├── metrics.py
├── utils.py
│
└── README.md
```

---

## ▶️ How to Run

### 1️⃣ Ingest Data

```
python3 scripts/ingest_local.py repos/Mintplex-Labs/anything-llm \
  --owner Mintplex-Labs \
  --repo anything-llm \
  --diffs
```

---

### 2️⃣ Setup RAG

```
python3 rag_setup.py
```

---

### 3️⃣ Run Agent Pipeline

```
python3 explanation_agent.py
```

---

### 4️⃣ Run RAG Pipeline

```
python3 rag_agent.py
```

---

### 5️⃣ Run Evaluation

```
python3 evaluation.py
```

---

## 🧠 Technologies Used

* Python 🐍
* Ollama (Llama3) 🤖
* ChromaDB 📦
* Sentence Transformers
* GitHub API

---

## 🎯 Key Features

✔ Multi-agent AI system
✔ Explainable AI outputs
✔ Context-aware reasoning (RAG)
✔ Real GitHub data analysis
✔ Evaluation metrics

---

## 🚀 Future Improvements

* LangGraph for agent orchestration
* Streamlit dashboard
* Advanced ML baseline comparison

---

## 👨‍💻 Contribution

This module focuses on:

* Agentic pipeline design
* LLM integration
* RAG implementation
* Evaluation framework

---

## 🏆 Conclusion

This project demonstrates how **multi-agent AI systems + RAG** can be used to analyze software development workflows and provide intelligent, explainable insights.

👉 Built as part of an advanced Machine Learning + LLM project.
