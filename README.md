# On-Device Campus Assistant

Offline question-answering tool for college curriculum documents. Runs locally on a laptop via Ollama, Qdrant, FastAPI, and Streamlit with exact page citations and zero cloud API fees.

## Submission Deliverables (Google Drive)
- **All Deliverables Folder (Videos, Excel Sheets & One-Page Note):** [Open Google Drive Folder](https://drive.google.com/drive/folders/1VjbbRWfUiH9QD0LarlywHnpAZEaFeoWw?usp=sharing)

## Quick Start (< 10 Minutes)
1. Ensure Docker Desktop and Ollama are running locally.
2. Pull the local model and start containers:
   ```bash
   ollama pull gemma3:1b
   docker-compose up --build -d
