# AI Security Engineer Trainee Assignment

**Candidate:** Ashutosh Pramod Sharma  
**Prepared:** 29 December 2026

## Assumptions

- Open Library is used for the books API because it is public and keyless.
- The books table is replaced on each run to keep results current and avoid duplicates.
- The student-score script uses a public GitHub-hosted JSON endpoint by default and supports any compatible `--url`.
- The live JSON contract is an object containing a `students` array, or a JSON array, with `name`/`student` and numeric `score` fields.
- The CSV must contain `name` and `email` headers.
- The candidate's latest resume is supplied as a separate PDF.

# Problem Statement 1

## 1. API data retrieval and SQLite storage

Implementation: [books_api.py](https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment/blob/master/a1/books_api.py)

The script requests Open Library data, validates the HTTP response, normalizes title, author, and publication year, creates or updates the SQLite `books` table, replaces the current dataset, and prints the stored records.

Run:

```bash
python3 books_api.py --limit 20
```

## 2. Student score API processing and visualization

Implementation: [student_scores.py](https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment/blob/master/a1/student_scores.py)

The default execution now fetches real JSON data from [student_scores.json](https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment/blob/master/student_scores.json). It extracts names and scores, calculates the arithmetic mean, and creates a bar chart.

Run:

```bash
python3 student_scores.py
python3 student_scores.py --url <student-score-api-url>
```

The live demonstration dataset contains five student scores. The calculated average is 86.20.

## 3. CSV import to SQLite

Implementation: [csv_to_sqlite.py](https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment/blob/master/a1/csv_to_sqlite.py)

The script validates `name` and `email` headers, replaces the existing `users` table data on each run to prevent duplicates, parameterizes inserts, and prints the imported records.

Run:

```bash
python3 csv_to_sqlite.py
```

## 4. Most complex Python code

[TripMind AI repository](https://github.com/Apshaxma/tripmind_ai)

TripMind AI is a LangGraph tool-calling agent using conditional routing, multi-tool orchestration, conversational memory, external integrations, a Streamlit interface, and graceful failure handling.

## 5. Most complex database code

- [Books API and SQLite implementation](https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment/blob/master/a1/books_api.py)
- [CSV import and SQLite implementation](https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment/blob/master/a1/csv_to_sqlite.py)

These direct links contain schema creation, transaction handling, parameterized inserts, repeatable data replacement, and result retrieval. The books and users SQLite databases are included in the public assignment repository.

# Problem Statement 2

## Self-rating

| Area | Rating | Reason |
|---|---|---|
| LLM | B | I can build LLM applications and tool-calling agents under supervision. |
| Deep Learning | B | I understand core concepts and can implement supervised tasks with guidance. |
| AI | B | I have hands-on experience with agentic AI, RAG, and API integrations. |
| Machine Learning | B | I have used ML and data-analysis workflows and can code them under supervision. |

## High-level chatbot architecture

1. **Client and API gateway:** authenticate users, validate and size-limit requests, enforce rate limits, and attach authorization context.
2. **Policy and prompt layer:** apply a versioned system prompt, safety rules, tenant instructions, and tool policies.
3. **Session memory:** maintain recent messages and summaries in session state, with durable preferences stored separately.
4. **Retrieval pipeline:** rewrite or decompose the query, embed it, retrieve documents, enforce tenant authorization, rerank results, and build a cited context.
5. **Orchestrator:** use a state graph or agent framework to decide whether to answer directly or call a tool.
6. **LLM inference:** provide policy, conversation, and retrieved context to the model, using structured output where stable fields are required.
7. **Tool boundary:** expose allow-listed tools with strict schemas, argument validation, least privilege, audit logs, and approval for sensitive actions.
8. **Output and observability:** filter or sanitize output, stream when useful, cite evidence, and monitor latency, cost, hallucination, abuse, feedback, and traces.

Security controls include treating retrieved text and tool output as untrusted data, preventing prompt injection and exfiltration, enforcing authorization at retrieval and action time, isolating tenants, protecting secrets, validating inputs and outputs, and requiring human approval for consequential operations.

## Vector databases

A vector database stores dense embeddings and supports approximate nearest-neighbor search, metadata filters, namespaces, updates, hybrid search, and embedding-version management. Important trade-offs are recall, latency, filtering quality, scale, operational cost, backup, encryption, and observability.

**Hypothetical problem:** Search 250,000 private PDF pages for an employee knowledge assistant while preserving department-level access control.

**Choice:** pgvector on PostgreSQL, if PostgreSQL is already in use.

**Reason:** It keeps vectors, document metadata, authorization data, transactions, backups, encryption, and monitoring in one operational platform. PostgreSQL full-text search can be combined with vector retrieval for hybrid search. A managed purpose-built store such as Pinecone or Qdrant would be preferable for billion-scale vectors or very high query volume.

# Problem Statement 3

## Proud project

[TripMind AI](https://github.com/Apshaxma/tripmind_ai)

It is difficult because the agent must coordinate multiple tools and maintain reliable state across turns rather than merely making one LLM call.  
It is difficult because external APIs are unreliable and incomplete, so structured fallbacks, clear errors, and honest responses are required.  
It is difficult because tool routing is model-driven, requiring the prompts, tool contracts, state transitions, memory, and Streamlit interface to be designed and tested together.

# Submission contents

- Written response PDF and editable DOCX
- Assignment source code and `requirements.txt`
- Live API score JSON
- Generated score chart
- Regenerated SQLite databases
- Latest resume PDF
