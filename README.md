# 🚀 AI Assessment System – Performance Summary Generator

## 📌 Project Overview

This project generates an **AI-based performance summary** for candidates and allows downloading a **final PDF report**.

It integrates:

* 📊 Analytics (scores, strengths, weaknesses)
* 🤖 AI Summary (via Ollama)
* 📄 PDF Generation
* 🌐 API + Dashboard

---

## 🏗️ Architecture

User → Dash UI → FastAPI → Ollama → PDF Download

---

## 📂 Project Structure

```
ai_assessment_summary/
│
├── app.py                # Dash frontend (UI + PDF download)
├── summary_api.py        # FastAPI backend (API endpoint)
├── performance_summary.py # AI + logic (Ollama integration)
├── test.py              # Simulated database (dummy backend)
├── README.md
├── .gitignore
```

---

## ⚙️ Technologies Used

* Python
* Dash (Frontend UI)
* FastAPI (Backend API)
* Ollama (AI Summary Generation)
* ReportLab (PDF generation)

---

## 🔄 Workflow

1. Data is fetched from `test.py` (acts like database)
2. Sent to FastAPI (`summary_api.py`)
3. Processed using AI (Ollama)
4. Summary returned to frontend
5. PDF is generated
6. User downloads report

---

## ▶️ How to Run (Step-by-Step)

### 1. Activate virtual environment

```
.venv\Scripts\activate
```

---

### 2. Install dependencies (if needed)

```
pip install fastapi uvicorn dash reportlab requests
```

---

### 3. Start Backend (Terminal 1)

```
python -m uvicorn summary_api:app --reload
```

---

### 4. Start Frontend (Terminal 2)

```
python app.py
```

---

### 5. Open in browser

```
http://127.0.0.1:8050
```

Click **Generate PDF Report** 🎯

---

## 🧪 Testing Without Database

Currently, `test.py` acts as a **mock database**.

Later:

* Replace `test.py`
* Connect real database (MongoDB / MySQL)

---

## 📄 Output

* A downloadable PDF containing:

  * Candidate details
  * Strong areas
  * Weak areas
  * AI-generated summary


