# AI interview study guide

Updated: 2026-12-13. Read `sources.md` before attributing claims to assigned materials. These are concise study notes, not transcripts. The 25 supplied video transcripts are available under `transcripts/` and take priority for source-specific judgments; the IBM summaries below originated in supplementary publisher material. Business examples and assessment prompts are original teaching applications.

## Anthropic course: S02

Use four lenses when diagnosing a failure: next-token generation, uneven trained knowledge, working-memory limits, and steerability. Fine-tuning shapes assistant behavior; confidence can be poorly calibrated. Verify precise facts, retrieve missing evidence, restore important context, and use tools for exact calculations. Clear goals and checkpoints help expose drift. Read `transcripts/anthropic-public-course.md` for the public written lesson material and source URLs. Three interactive activities and full video transcripts were unavailable. See `source-notes/S02-anthropic.md` for the coverage record.

## S03: How LLMs work

LLMs learn statistical relationships from large text collections. Text is divided into tokens, represented numerically, and processed by a neural network. Training adjusts parameters to reduce prediction error; generation applies the trained model to context. Next-token prediction supports fluent writing without guaranteeing factual accuracy.

Original practice prompt: Explain training versus inference using a business document example.
Watch for: Calling generated text a verified database lookup.
Evidence and limitations: `source-notes/S03-ibm.md`.

## S04: AI, machine learning and generative AI

AI is the broad field. Machine learning is a subset that learns from data; deep learning uses multilayer neural networks. Generative AI concerns producing content. These labels describe related dimensions rather than interchangeable technologies; business tasks can also use classification, forecasting, or explicit rules.

Original practice prompt: Distinguish invoice classification, sales prediction, and drafting an invoice explanation.
Watch for: Treating every AI application as a generative chatbot.
Evidence and limitations: `source-notes/S04-ibm.md`.

## S05: Transformers

Transformers process sequences through attention, combining information about relationships between tokens. Positional information represents order. Their architecture supports parallel processing during training. Transformer variants include encoders, decoders, and encoder-decoder systems; they are used beyond conversational text.

Original practice prompt: Explain why context helps distinguish different meanings of a word.
Watch for: Describing attention as human awareness or claiming all transformers are chatbots.
Evidence and limitations: `source-notes/S05-ibm.md`.

## S06: Context windows

A context window limits the tokens available to a model for a request. Conversations and documents that exceed it need truncation, summarization, or selective retrieval. Longer windows carry computational trade-offs. Context should be selected and organized rather than assuming a model can use every supplied detail equally well.

Original practice prompt: Explain how you would handle a long annual report and preserve important constraints.
Watch for: Equating context length with permanent learning.
Evidence and limitations: `source-notes/S06-ibm.md`.

## S07: Hallucinations

Hallucinations are outputs that appear plausible but are inaccurate or unsupported. Data limitations and generation behavior can contribute. Grounding and checking evidence reduce risk; they do not justify assuming every output is correct. The consequences of mistakes should determine the level of review.

Original practice prompt: Describe how to verify an AI-generated explanation containing citations.
Watch for: Assuming confidence or fluent language proves correctness.
Evidence and limitations: `source-notes/S07-ibm.md`.

## S08: Probabilistic versus deterministic outcomes

Business rules encode conditions and constraints explicitly, often as conditional logic. They can route approvals using thresholds and enforce policies consistently. This differs from asking a generative model to interpret a flexible language task. Combining interpretation with separately enforced rules can support a business workflow.

Original practice prompt: Choose which parts of an invoice approval process use AI and which use rules.
Watch for: Letting generated text override a fixed approval threshold.
Evidence and limitations: `source-notes/S08-ibm.md`.

## S09: Embeddings

Word embeddings represent words as numerical vectors. Geometric relationships can capture semantic associations learned from data. Representations support comparison and language-processing tasks. An embedding is a representation used by a system, not an explanation or proof that two statements are factually equivalent.

Original practice prompt: Explain why a semantic search might find documents using different wording.
Watch for: Treating semantic proximity as evidence of truth.
Evidence and limitations: `source-notes/S09-ibm.md`.

## S10: Vector databases

Vector databases store and index vectors and support similarity search. Embeddings represent content for retrieval; queries can also be embedded and compared. This enables semantic retrieval across unstructured material. It serves a different purpose from exact structured-record lookup, although systems can combine these capabilities.

Original practice prompt: Explain the roles of the embedding model and vector database in document search.
Watch for: Saying a vector database generates the final language answer.
Evidence and limitations: `source-notes/S10-ibm.md`.

## S11: Retrieval-augmented generation (RAG)

RAG retrieves relevant external material and supplies it to a generator with the user request. A typical system includes a knowledge base, retriever, coordination layer, and generator. Retrieval quality, document currency, and context limits affect results. Retrieval augments inference rather than automatically changing model weights.

Original practice prompt: Outline an internal policy assistant from question to evidence-based answer.
Watch for: Claiming RAG is model retraining or eliminates all hallucinations.
Evidence and limitations: `source-notes/S11-ibm.md`.

## S12: Prompt versus context engineering

Prompt engineering shapes instructions. Context engineering manages the broader information available at inference: instructions, retrieved documents, conversation history, and tool outputs. It includes selecting, formatting, and updating that information. RAG provides one way to supply relevant material within this wider process.

Original practice prompt: Compare rewriting a prompt with fixing the documents and history provided to a model.
Watch for: Treating a longer prompt as a substitute for relevant evidence.
Evidence and limitations: `source-notes/S12-ibm.md`.

## S13: Tool calling

Tool calling connects model-driven requests to external capabilities such as search, databases, or computation. Tools have descriptions and structured inputs. Application code executes requests and returns results for further processing. Tool access can supply current information or perform operations beyond language generation.

Original practice prompt: Describe a lookup followed by a calculation and a user-facing explanation.
Watch for: Assuming a model proposing a tool call means the operation succeeded.
Evidence and limitations: `source-notes/S13-ibm.md`.

## S14: MCP and APIs

MCP standardizes connections between AI applications and external tools or context sources. It complements APIs and agent frameworks rather than replacing them. An underlying service can still expose an API. Model or application logic chooses actions; the connection standard alone does not determine the workflow.

Original practice prompt: Explain how an MCP server could expose an existing business API.
Watch for: Claiming MCP replaces authorization or autonomously decides business goals.
Evidence and limitations: `source-notes/S14-ibm.md`.

## S15: AI agents

AI agents pursue tasks through planning, tool use, and interaction with their environment. They can adapt their actions using results. More autonomy introduces risks including loops, privacy exposure, and dependencies. Logs, interruption mechanisms, and human supervision help keep behavior accountable.

Original practice prompt: Explain how an agent differs from a model that only drafts a reply.
Watch for: Assuming autonomy guarantees correct or safe decisions.
Evidence and limitations: `source-notes/S15-ibm.md`.

## S16: Business workflows

Agentic workflows coordinate multiple steps involving models, tools, results, and feedback. A system can adapt its next step based on observations, while a fixed workflow follows predefined routing. Business integration and oversight remain important even when execution is adaptive.

Original practice prompt: Outline exception handling when an invoice lookup returns no purchase order.
Watch for: Calling every automated sequence an autonomous agent.
Evidence and limitations: `source-notes/S16-ibm.md`.

## S17: Agent skills

The publisher description presents skills as procedural knowledge that helps agents perform real work and follow workflows, alongside LLMs, RAG, and MCP. Only that description was accessible; specific demonstrations, file formats, or detailed claims from the video are not verified here.

Original practice prompt: In this project, identify the interview procedure stored in SKILL.md.
Watch for: Treating an instruction file as a newly trained model.
Evidence and limitations: `source-notes/S17-ibm.md`.

## S18: Memory

Agent memory requires mechanisms for retaining and retrieving information. Short-term memory concerns current interaction context; longer-term storage can persist across sessions. Episodic memory records events, semantic memory stores facts, and procedural memory stores how to do tasks. These categories overlap rather than forming four equivalent storage products.

Original practice prompt: Give an example of each type in an assistant and explain what persists.
Watch for: Assuming retaining chat text automatically retrains model parameters.
Evidence and limitations: `source-notes/S18-ibm.md`.

## S19: Reasoning models

Reasoning models are trained to perform multistep problem solving, often using intermediate generated steps and additional inference computation. They can improve some tasks, with time and resource trade-offs. Reasoning terminology does not establish human-like awareness, and intermediate steps do not by themselves prove a result correct.

Original practice prompt: Explain when additional reasoning is useful and how you would validate its answer.
Watch for: Treating a long explanation as proof of correctness.
Evidence and limitations: `source-notes/S19-ibm.md`.

## S20: Complete AI systems

An AI stack combines layers of technology and infrastructure needed to build and operate an AI system. Data, models, development tools, deployment infrastructure, and application integration work together. Evaluating a business application therefore requires examining the whole system rather than choosing a language model alone.

Original practice prompt: Identify the data, model, integration, and interface in this simulator.
Watch for: Equating an API-connected model with an entire business system.
Evidence and limitations: `source-notes/S20-ibm.md`.

## S21: Prompt injection

Prompt injection places instructions in inputs that an application should treat as data. It can arrive directly or through retrieved material. Filters have limitations. Least privilege limits damage, and human review can constrain consequential actions. A system prompt alone is insufficient as a security boundary.

Original practice prompt: Explain how a malicious instruction inside a retrieved invoice should be handled.
Watch for: Assuming telling a model to ignore attacks guarantees protection.
Evidence and limitations: `source-notes/S21-ibm.md`.

## S22: Benchmarks

Benchmarks assess models on defined tasks using datasets, metrics, and scoring procedures. They help comparison but measure selected capabilities. Training-test overlap can inflate performance. Business evaluation should include representative tasks and requirements instead of relying on one leaderboard position.

Original practice prompt: Explain why a strong benchmark result may not predict invoice-processing quality.
Watch for: Treating one benchmark score as universal business readiness.
Evidence and limitations: `source-notes/S22-ibm.md`.

## S23: Evaluating AI outputs

LLM evaluation assesses output quality using tasks, datasets, criteria, and human or automated assessment. An LLM can act as a judge, but its judgments also require evaluation. Model capability and the performance of an integrated application are related but distinct evaluation targets.

Original practice prompt: Design a rubric and human spot-check process for interview feedback.
Watch for: Treating an automated judgment as independent ground truth.
Evidence and limitations: `source-notes/S23-ibm.md`.

## S24: Explainability

Explainable AI aims to make model behavior and outcomes understandable to people. It supports transparency, inspection, and governance, including in financial services. An explanation should help a reviewer assess a decision; it does not remove the need to test performance and fairness.

Original practice prompt: Explain what a business reviewer would need to understand a credit-related prediction.
Watch for: Equating an understandable explanation with a correct or fair decision.
Evidence and limitations: `source-notes/S24-ibm.md`.

## S25: Synthetic data

Synthetic data is artificially generated to resemble or simulate relevant data. It can supplement scarce examples and support testing. Risks include inherited bias, privacy-accuracy trade-offs, and deterioration from unsuitable reuse of generated data. Quality and downstream usefulness need validation.

Original practice prompt: Explain how artificial invoice examples could help testing and where they could mislead.
Watch for: Assuming generated data is automatically unbiased or private.
Evidence and limitations: `source-notes/S25-ibm.md`.

## S26: Selecting business applications

The publisher episode overview emphasizes fitting the technology to the business problem, comparing generative AI with other techniques, total cost of ownership, return on investment, and compatibility with existing IT. The accessible page does not enumerate its four considerations, so this note does not invent them.

Original practice prompt: Compare an AI option against a simpler baseline using benefit, cost, feasibility, and risk.
Watch for: Choosing a use case solely because generative AI is popular.
Evidence and limitations: `source-notes/S26-ibm.md`.

