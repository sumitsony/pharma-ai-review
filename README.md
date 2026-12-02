# Pharma AI Document Reviewer

An intelligent, containerized web application designed to scan pharmaceutical production documents (BMR/BPR) for missing critical fields based on ALCOA+ data integrity principles. 

## Features
* Automated validation of Batch Numbers, Dates, and Signatures.
* Interactive web interface for QA review.
* Fully containerized for consistent deployment across local and cloud environments.

## Tech Stack
- **Application:** Python, Streamlit, Regex Engine
- **Containerization:** Docker (Built in Kali Linux WSL)
- **Cloud Infrastructure:** AWS EC2 (Ubuntu)
- **Registry:** Docker Hub

## Architecture Workflow
1. Code and UI developed locally in Python/Streamlit.
2. Application containerized using a custom `Dockerfile`.
3. Image pushed to Docker Hub (`sumitsony/pharma-app:latest`).
4. Image pulled and run on an AWS EC2 `t2.micro` instance.
5. Traffic allowed via AWS Security Group (Port 8501).

## How to Run Locally (Docker)
```bash
docker build -t pharma-app .
docker run -d -p 8501:8501 pharma-app

**##How to Deploy to Cloud (AWS)**

# On the AWS Server
docker pull sumitsony/pharma-app:latest
docker run -d -p 8501:8501 --name pharma-app sumitsony/pharma-app:latest

**🚀 Future Optimizations (To-Do)**
□ Implement Multi-stage Docker builds to reduce image size from 1GB to <100MB.
□ Add Tesseract OCR for reading scanned/handwritten PDFs (currently relies on text-based PDFs).
□ Implement user authentication (Login screen) for QA managers.
□ Move logic to a FastAPI backend and connect to a PostgreSQL database for audit trails.
