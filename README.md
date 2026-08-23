# Week 6 — RAG Chatbot for Private Equity Due Diligence

## Objective

This project extends the Week 5 semantic-search engine into an end-to-end Retrieval-Augmented Generation (RAG) chatbot.

The system retrieves relevant due diligence chunks from Qdrant, assembles them as numbered evidence, and asks Claude to answer only from that retrieved context.

The chatbot is designed to:

- retrieve relevant evidence at chunk level;
- generate answers grounded only in retrieved documents;
- cite claims using numbered references such as `[1]`, `[2]`;
- expose the exact source chunks through `/sources`;
- refuse questions that are not supported by the knowledge base.

---

## RAG Architecture

```text
OFFLINE INGESTION

20 PE / DD documents
        ↓
Parse documents
        ↓
Structural chunking
~350 tokens + ~50-token overlap
        ↓
Generate embeddings
        ↓
Store chunks + metadata in Qdrant
        ↓
114 searchable chunks


ONLINE ANSWERING

User question
        ↓
Embed question
        ↓
Retrieve top-5 chunks
        ↓
Assemble numbered context
[1] [2] [3] [4] [5]
        ↓
Claude
        ↓
Grounded answer + citations
        ↓
/sources shows source + chunk + score

## Submission Summary

Week 6 RAG chatbot completed with:

- 20-document PE due diligence corpus
- Structural chunking with overlap
- 114 indexed chunks
- Stable IDs with idempotent Qdrant upsert
- Chunk-level semantic retrieval
- Claude-based grounded generation
- Numbered citations mapped to source + chunk
- `/sources` inspection command
- 5 verified cited Q&As
- 2 verified refusal cases
- 6+ meaningful commits