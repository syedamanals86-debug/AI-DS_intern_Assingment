On-Device Campus Curriculum Assistant

A private, offline-capable AI document assistant built to run 100% locally on a standard laptop using Docker, Ollama (gemma3:1b), Qdrant, and Streamlit. Indexed on the AICTE Model Curriculum for B.Tech in Computer Science and Engineering (Artificial Intelligence & Data Science, 2021), it answers student and faculty questions with exact page citations, zero cloud API costs, and complete data privacy.

Quick Links

• 3-Minute Demo & Pitch Video: [Watch Demo Video](https://drive.google.com/file/d/1LflEb5OG5gHaf_Hz0olKUK1Y_CfMzgjD/view?usp=sharing)

• One-Page Summary Note: See SUMMARY.md

• University AI-Readiness Scoring Sheet (Part C): See the attached Excel/CSV spreadsheet in this repository

• Evaluation Logs (Part B): eval/results_before.csv & eval/results_after.csv

How to Run Locally (Under 10 Minutes)


Prerequisites

• Docker Desktop running in the background
• Ollama installed and running locally

1. Pull the Local Model & Start Containers

bash
ollama pull gemma3:1b
docker-compose up --build -d
Use code with caution.

2. Index the Curriculum PDF

1. Open http://localhost:8501 in your browser.
2. Upload docs/aicte_aids_curriculum.pdf and click Process PDF.

3. Run the 25-Question Evaluation & Report

bash
docker-compose exec api python evaluate25.py before
docker-compose exec api python evaluate25.py after
docker-compose exec api python report25.py
Use code with caution.

Evaluation Results (Before vs. After Query Rewrite)

Benchmarked across 25 questions (10 easy, 10 hard, 5 unanswerable) comparing baseline retrieval (Before) against query rewriting (After):

Metric	Before (No Rewrite)	After (Rewrite)
Accuracy
	56.0% (14/25)	60.0% (15/25)
Right Page Retrieved
	85.0% (17/20)	70.0% (14/20)
Average Response Time
	38.3 s	34.3 s
Model Memory Footprint
	0.88 GB	0.88 GB
Made-Up (Hallucination) Rate
	28.0% (7/25)	28.0% (7/25)

Evaluation Results (Before vs. After Query Rewrite)Export to Sheets

Key Findings & Three Worst Failures

Query rewriting improved overall accuracy from 56% to 60% (boosting hard multi-part questions from 4/10 to 6/10) and reduced average latency by ~4 seconds per query, though broad rewrites slightly reduced exact-page hits on exact course codes.
1. Unanswerable Question Hallucination (Q23 — Faculty-to-Student Ratio): Asked for the mandatory program-wide faculty-to-student ratio (not stated in the PDF), the model confidently answered 1:20 by pulling a mentor ratio out of context from Page 153 (which applies only to the 3-week Student Induction Program).
2. Fabricated Arithmetic & Contradictory Logic (Q19 — Semester III vs. IV Credits): In the After run, retrieval missed Pages 25–26; the model invented numbers (Semester IV: 3 + 4 = 7, Semester III: 3 + 5 = 8) and concluded Semester IV had more credits despite 7 < 8 (actual totals: 27.5 vs. 20.5).
3. Self-Contradiction Against Own Citation (Q8 — Design Thinking Credits): The model stated "The Design Thinking course carries 2 credits" immediately followed by "Source 1, page 49 states Number of Credits: 1".

University AI-Readiness Analysis (Part C)

Scored 25 private Indian universities on a weighted 100-point scale using NIRF 2025 metrics (NIRF Score 35%, Tech Focus 30%, Placement % 20%, Median Salary 15%) and public AI initiatives:
1. BITS Pilani (92.45 / 100)
2. Manipal Academy of Higher Education (MAHE) (82.60 / 100)
3. SRM Institute of Science and Technology (80.95 / 100)
4. KIIT (80.64 / 100)
5. Amrita Vishwa Vidyapeetham (78.06 / 100)
