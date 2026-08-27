# 🚀 Intelligent Analytics Extractor

An automated, enterprise-grade data normalization pipeline utilizing Large Language Models (LLMs) and Pydantic to extract, structure, and strictly validate unstructured text into database-ready JSON.

## 📖 Overview
In modern data analytics, unstructured data ingestion is a major bottleneck. Analytics teams frequently receive chaotic text summaries, unstructured email reports, and raw data dumps that require manual cleaning before visualization or database storage.

This project solves that bottleneck by providing a highly modular, AI-driven extraction engine. It leverages natural language processing to understand context, alongside rigid programmatic validation to ensure data integrity.

## 🏗️ Architecture
The repository is designed with strict separation of concerns, following Object-Oriented Programming (OOP) principles:

1. **`schemas.py` (The Validator):** Uses `pydantic` to define the strict data contracts. It acts as a gatekeeper, ensuring the LLM's output conforms to precise data types (e.g., forcing contract values to be integers and statuses to be booleans).
2. **`llm_client.py` (The Engine):** An OOP wrapper around the AI provider (configured for Google Gemini, easily adaptable to Azure OpenAI). It securely handles API authentication and model generation requests.
3. **`main_pipeline.py` (The Orchestrator):** The central pipeline that ingests raw data, coordinates with the LLM for extraction, parses the raw JSON, and iterates the data through the Pydantic validators.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **AI Integration:** Google GenAI SDK (Gemini) / Azure OpenAI SDK
* **Data Validation:** Pydantic
* **Data Parsing:** JSON (Standard Library)

## 📊 Business Value
* **Efficiency:** Eliminates hours of manual data entry and cleaning.
* **Accuracy:** Pydantic validation prevents malformed data (like text strings appearing in integer columns) from crashing downstream SQL databases or breaking dashboards.
* **Flexibility:** The OOP design allows the AI provider (Google/Azure/OpenAI) to be hot-swapped in `llm_client.py` without rewriting the validation logic or business rules.

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have the required libraries installed:
```bash
pip install pydantic google-genai
```

### 2. Environment Variables
Secure your API keys by setting them in your local environment.
* **Windows (PowerShell):** `$env:Google="YOUR_API_KEY"`
* **Mac/Linux:** `export Google="YOUR_API_KEY"`

### 3. Execution
Run the orchestrator to process the sample data:
```bash
python main_pipeline.py
```

### Example Output
```text
Sending data to Google...

--- Validated Database Records ---
client_name='TechCorp' contract_value=50000 is_active=True department='engineering'
client_name='Global Dynamics' contract_value=120000 is_active=False department='hr'
client_name='Omega Ltd' contract_value=75000 is_active=True department='marketing'
```

---
*Developed by Bilal Ansari | AI Engineering Portfolio Project*
