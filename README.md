# DeepThought AI Supervisor Feedback Analyzer

## Project Overview

This project is an AI-powered supervisor feedback analysis system built for the DeepThought Software Developer Assignment.

The system analyzes supervisor feedback transcripts and generates:

- Performance score
- Strengths
- Weaknesses
- Evidence validation
- Confidence score

The project focuses heavily on:
- AI reliability
- Hallucination control
- Explainable AI outputs
- Evidence-based evaluation

---

# Features

- AI-based transcript analysis
- Evidence extraction
- Hallucination prevention
- Confidence scoring
- JSON structured outputs
- Frontend + backend architecture
- Responsive UI

---

# Tech Stack

## Frontend
- HTML
- CSS
- JavaScript

## Backend
- Python Flask

## AI Model
- Groq API
- Llama 3.3 70B Versatile

---

# Hallucination Control Strategy

The system uses multiple guardrails to reduce hallucinations:

1. Strict prompting
2. Evidence validation
3. Transcript matching
4. JSON-only outputs
5. Score validation
6. Deterministic backend checks

---

# Architecture Flow

Transcript Input
↓
Frontend UI
↓
Flask Backend
↓
LLM Analysis
↓
JSON Validation
↓
Evidence Verification
↓
Final Structured Output

---

# Example Input

Rahul communicates well with the team and completes assigned tasks on time. However, he needs to improve initiative and independent problem solving.

---

# Example Output

- Score: 7/10
- Confidence: 92%
- Strengths:
  - Team communication
  - Timely task completion

- Weaknesses:
  - Initiative
  - Independent problem solving

---

# Setup Instructions

## Backend

```bash
pip install flask flask-cors python-dotenv groq
python app.py