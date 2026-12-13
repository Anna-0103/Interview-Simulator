# Assigned source coverage

Updated: 2026-12-13. This register distinguishes supplied transcripts, public course reading notes, and supplementary notes.

## Current material

- S01 and S03-S26: 25 user-supplied transcript files are available under `transcripts/`. Their contents have been preserved exactly; they have not been independently compared with the original audio. Caption errors or omissions may remain.
- S02: public Anthropic course reading notes cover the written material from 10 of 13 lesson pages. Three interactive activities, embedded video transcripts, the embedded memory test, and the quiz are not included.
- Do not claim that all audiovisual material has been independently verified or that the course has been completed.

| ID | Assigned material | Primary local material | Status |
| --- | --- | --- | --- |
| S01 | [Karpathy: Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | [Supplied transcript](transcripts/karpathy-deep-dive-llms.txt) | User supplied; no timestamps; not audio verified |
| S02 | [Anthropic: AI Capabilities and Limitations](https://www.coursera.org/learn/ai-capabilities-and-limitations) | [Public reading notes](transcripts/anthropic-public-course.md) | Paraphrases with lesson links; access gaps stated |
| S03 | [How LLMs work](https://www.youtube.com/watch?v=5sLYAQS9sWQ) | [Supplied transcript](transcripts/how-llms-work.txt) | User supplied; not audio verified |
| S04 | [AI, machine learning and generative AI](https://www.youtube.com/watch?v=qYNweeDHiyU) | [Supplied transcript](transcripts/AI-ML-DL-GenAI-Explained.txt) | User supplied; not audio verified |
| S05 | [Transformers](https://www.youtube.com/watch?v=ZXiruGOCn9s) | [Supplied transcript](transcripts/transformers.txt) | User supplied; not audio verified |
| S06 | [Context windows](https://www.youtube.com/watch?v=-QVoIxEpFkM) | [Supplied transcript](transcripts/context-windows.txt) | User supplied; not audio verified |
| S07 | [Hallucinations](https://www.youtube.com/watch?v=cfqtFvWOfg0) | [Supplied transcript](transcripts/hallucinations.txt) | User supplied; not audio verified |
| S08 | [Probabilistic versus deterministic outcomes](https://www.youtube.com/watch?v=i1ZmNUbRGD4) | [Supplied transcript](transcripts/probabilistic-versus-deterministic-outcomes.txt) | User supplied; not audio verified |
| S09 | [Embeddings](https://www.youtube.com/watch?v=wgfSDrqYMJ4) | [Supplied transcript](transcripts/embeddings.txt) | User supplied; not audio verified |
| S10 | [Vector databases](https://www.youtube.com/watch?v=t9IDoenf-lo) | [Supplied transcript](transcripts/vector-databases.txt) | User supplied; not audio verified |
| S11 | [Retrieval-augmented generation (RAG)](https://www.youtube.com/watch?v=T-D1OfcDW1M) | [Supplied transcript](transcripts/retrieval-augmented-generation.txt) | User supplied; not audio verified |
| S12 | [Prompt versus context engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8) | [Supplied transcript](transcripts/prompt-versus-context-engineering.txt) | User supplied; not audio verified |
| S13 | [Tool calling](https://www.youtube.com/watch?v=h8gMhXYAv1k) | [Supplied transcript](transcripts/tool-calling.txt) | User supplied; not audio verified |
| S14 | [MCP and APIs](https://www.youtube.com/watch?v=7j1t3UZA1TY) | [Supplied transcript](transcripts/mcp-versus-api.txt) | User supplied; not audio verified |
| S15 | [AI agents](https://www.youtube.com/watch?v=F8NKVhkZZWI) | [Supplied transcript](transcripts/ai-agents.txt) | User supplied; not audio verified |
| S16 | [Business workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k) | [Supplied transcript](transcripts/business-workflows.txt) | User supplied; not audio verified |
| S17 | [Agent skills](https://www.youtube.com/watch?v=Lg-meK5IU8Q) | [Supplied transcript](transcripts/agent-skills.txt) | User supplied; not audio verified |
| S18 | [Memory](https://www.youtube.com/watch?v=BacJ6sEhqMo) | [Supplied transcript](transcripts/memory.txt) | User supplied; not audio verified |
| S19 | [Reasoning models](https://www.youtube.com/watch?v=enLbj0igyx4) | [Supplied transcript](transcripts/reasoning-models.txt) | User supplied; not audio verified |
| S20 | [Complete AI systems](https://www.youtube.com/watch?v=RRKwmeyIc24) | [Supplied transcript](transcripts/complete-ai-systems.txt) | User supplied; not audio verified |
| S21 | [Prompt injection](https://www.youtube.com/watch?v=jrHRe9lSqqA) | [Supplied transcript](transcripts/prompt-injection.txt) | User supplied; not audio verified |
| S22 | [Benchmarks](https://www.youtube.com/watch?v=kDY4TodQwbg) | [Supplied transcript](transcripts/benchmarks.txt) | User supplied; not audio verified |
| S23 | [Evaluating AI outputs](https://www.youtube.com/watch?v=trfUBIDeI1Y) | [Supplied transcript](transcripts/evaluating-ai-outputs.txt) | User supplied; not audio verified |
| S24 | [Explainability](https://www.youtube.com/watch?v=jFHPEQi55Ko) | [Supplied transcript](transcripts/explainability.txt) | User supplied; not audio verified |
| S25 | [Synthetic data](https://www.youtube.com/watch?v=HIusawrGBN4) | [Supplied transcript](transcripts/synthetic-data.txt) | User supplied; not audio verified |
| S26 | [Selecting business applications](https://www.youtube.com/watch?v=C1ecR-sIE1A) | [Supplied transcript](transcripts/selecting-business-applications.txt) | User supplied; not audio verified |

## Source priority and use

1. For Karpathy and IBM, consult the supplied transcript before making a source-specific judgment. Do not edit the transcript to remove a questionable claim. Flag uncertainty separately and distinguish course wording from technical qualification.
2. For Anthropic, use `transcripts/anthropic-public-course.md`, which gives each public lesson URL and clearly marks unavailable content. These are reading notes, not exact course quotations or transcripts. The assigned Coursera and public Claude Academy versions may differ.
3. Earlier IBM article notes in `source-notes/S03-ibm.md` through `S26-ibm.md` remain supplementary. Their original access notes describe the earlier web retrieval attempt; the table above is the current availability register.
4. `concepts.md` is a concise study guide, not a verbatim transcript. Its IBM summaries were originally based on supplementary publisher articles. It must not override a supplied course transcript without explanation.
5. No invented timestamps, quotations, source verification, or course-completion claims. File presence alone does not establish completeness.

## Implementations

The local interview procedure reads knowledge notes, this register, and supplied source material. The website loads `concepts.md`, this register, and the Anthropic reading notes. It does not currently send the 25 full video transcripts to Gemini. Its two-question flow is unchanged.

## Original access findings

The initial YouTube reader did not expose captions. The user subsequently supplied the 25 video transcript files. Public Anthropic lesson pages were read directly; no signed-in Coursera session was accessed.
