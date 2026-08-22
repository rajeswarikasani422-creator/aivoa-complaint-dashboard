# 📋 AIVOA — AI Complaint Dashboard

> An AI-powered customer complaint management system — log, assess, and edit complaints entirely through natural language, no manual form-filling.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)
![Status](https://img.shields.io/badge/status-in%20development-yellow)

---

## ✨ What it does

Instead of manually filling out complaint forms, AIVOA lets you **describe the issue in plain language** — the AI chatbot reasons through it and populates every structured field for you.

## 🧰 Core Tools

### 1. 📝 Log Complaint Tool ✅
Works like a conversational assistant — simply describe the complaint, and the AI understands and fills in:
- **Product & Batch Identification** — product name, batch/lot number
- **Facility & Material Impact** — original site block, impacted non-product materials (NPM)
- **Structured Defect Summary**

No manual data entry — everything is captured from the chatbot conversation.

### 2. 🧠 AI Copilot Risk Assessment ✅
The AI uses its own reasoning to automatically populate a risk assessment:
- Suggests **severity** (e.g. Major, Minor)
- Recommends a **next action**
- Generates an **initial risk assessment**

### 3. ✏️ Edit Complaint Tool ✅
If any logged data is wrong, just describe the correction in a follow-up prompt. The AI:
- Edits the relevant fields automatically
- Updates **both** the complaint log **and** the risk assessment tool
- Preserves all other existing details

### 4. 📄 Document Extraction Tool 🚧 *(planned)*
Upload a PDF of existing complaint records, and the AI will extract the data and update the complaint log automatically — no re-typing historical data. Not yet implemented.

## 🛠️ Tech Stack

- **Language:** Python
- **AI Reasoning:** Groq LLM
- **Interface:** Web-based chatbot dashboard

## 🔮 Status

🚧 3 of 4 core tools implemented (Log, Edit, Risk Assessment). Document Extraction tool is planned next. Built as part of a training/internship assignment.

---

Built as part of ongoing AI agent development practice.

