One-Page Summary Note: On-Device AI Campus Curriculum Assistant


1. Overview & Motivation

I built a private, on-device Retrieval-Augmented Generation (RAG) assistant running locally via Docker and Ollama (gemma3:1b, 0.88 GB memory footprint) to answer student and faculty queries from the AICTE Model Curriculum for B.Tech in AI & Data Science (2021) with exact page citations. Keeping the entire pipeline on a single laptop ensures 100% data privacy (no institutional PDFs or student queries leave the device), ₹0 ongoing cloud API costs, and full offline availability.

2. Evaluation Results (Before vs. After Query Rewrite)

I evaluated the assistant on 25 questions (10 easy, 10 hard, 5 unanswerable) comparing baseline retrieval (Before) against query rewriting (After):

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

2. Evaluation Results (Before vs. After Query Rewrite)Export to Sheets
Key Takeaway: Query rewriting improved overall accuracy from 56% to 60% (especially on multi-part hard questions, jumping from 4/10 to 6/10) and reduced latency by ~4 seconds per query, though broad rewrites slightly lowered exact-page retrieval on exact course-code lookups.

Three Worst Failures

1. Unanswerable Question Hallucination (Q23 — Faculty-to-Student Ratio): When asked for the mandatory program-wide faculty-to-student ratio (not specified in the PDF), the model confidently claimed 1:20. It pulled 1:20 out of context from Page 153, which only refers to UHV faculty mentors during the 3-week Student Induction Program.
2. Fabricated Arithmetic & Contradictory Logic (Q19 — Semester III vs. IV Credits): In the After run, retrieval missed Pages 25–26; the model invented numbers (Semester IV: 3 + 4 = 7 credits, Semester III: 3 + 5 = 8 credits) and concluded that Semester IV has more credits even though 7 < 8 (the actual totals are 27.5 vs. 20.5).
3. Self-Contradiction Against Own Citation (Q8 — Design Thinking Credits): The model answered "The Design Thinking course carries 2 credits" immediately followed by "Source 1, page 49 states Number of Credits: 1", showing that a 1B parameter model can misread numbers even when retrieving the exact right chunk.

3. Time Spent Breakdown

• Part A (Environment Setup & On-Device RAG Build): ~1.5 hours (configuring Docker Compose, pulling gemma3:1b via Ollama, and indexing the 157-page AICTE PDF).
• Part B (25-Question Benchmark, Grading & Analysis): ~1.5 hours (running evaluate25.py before/after passes, manually auditing all 50 responses against PDF pages, and generating metrics).
• Part C (Private Indian Universities AI-Readiness Scoring): ~1.5 hours (compiling NIRF 2025 metrics, building the weighted 100-point scoring model across 25 private universities, and researching top-5 AI initiatives).
• Part D (Demo Video, Documentation & GitHub Packaging): ~1.0 hour (recording the 3-minute Vice Chancellor/CTO pitch, writing the README, and publishing the repository).

4. What I Would Build in Week One

1. Hybrid Search (BM25 Keyword + Vector Embeddings): Combine lexical keyword matching with dense embeddings so exact course codes (e.g., PC302, HS104) and semester headers never get diluted by query rewriting.
2. Table-Aware PDF Chunking: Parse credit-breakup and semester-wise tables into structured Markdown/JSON before embedding so numeric lookups (like semester totals and credit weights) stay intact.
3. Strict Grounding & Refusal Verification: Add a lightweight post-generation check that verifies quoted numbers against retrieved chunks and enforces a clean "I could not find that in the document" refusal whenever retrieval confidence falls below a threshold.
4. Streaming Responses & Quantized Caching: Enable token streaming in the Streamlit UI and cache frequent curriculum queries so perceived response time drops from ~34s to under 2 seconds.