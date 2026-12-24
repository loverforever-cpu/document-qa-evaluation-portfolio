# Document-grounded Q&A evaluation | Portfolio Demo v0.2

A compact demonstration of document-QA dataset services: English questions, traceable source evidence and explicit grading criteria. Fourteen unique questions across seven categories, on two original fictional documents. This is AI-assisted synthetic work; it is not a completed client project, a benchmark result or independently human-verified professional work.

## Contents
- sources/: the two fictional source documents, byte-identical to v0.1.
- questions/questions.json: machine-readable question-only input; QUESTIONS.md is a readable question-only rendering. The blank owner response template is for recording actual review.
- gold/dataset.json: the authoritative JSON records, reference answers, evidence identifiers, exact section quotations, rationale and item-level scoring rubrics. ANNOTATED_EXAMPLES.md is the readable answer key.
- gold/challenge_examples.json: four separately labeled missing-evidence or unsupported-answer test designs; not counted among the 14 primary records and not run on a model.
- quality/AI_REVIEW.md and quality/OWNER_REVIEW_TEMPLATE.md: AI editorial decisions, structural validation scope and pending human acceptance.
- quality/validate.py and SHA256SUMS.txt: standard-library archive validator and content checksums.

## How to evaluate
Provide only the source documents and question-only input during testing or blind answering, not the gold folder or editorial notes. Use independent question contexts so previous answers do not reveal later questions. Evaluate semantic coverage, citation sufficiency and applicable requested format separately. Equivalent wording and equivalent sufficient source citations are acceptable. Evidence identifiers are local gold labels; respondents should cite the document and section, not guess the gold IDs.

Coverage is two items each for summarization, geographic/location extraction, comparison, fact-based retrieval, cross-section multi-hop reasoning, logical reasoning, and contextual interpretation. Some categories naturally overlap.

## Revision and limits
v0.2 removes an unsupported automatic-waitlist inference, strengthens contextual interpretation and clarifies both summaries. QA011 remains unchanged. The source bytes and v0.1 archive hash are recorded in the JSON. AI editorial checking and mechanical validation are distinct from human acceptance, which remains pending, as does actual owner timing. The documents are short and fictional: this sample cannot establish production accuracy, throughput or performance on noisy, complex client PDFs. No customer or private research materials are included.

## Methodological inspiration
- HotpotQA (Yang et al., EMNLP 2018): explicit supporting facts for multi-hop questions and comparison. https://aclanthology.org/D18-1259/
- QASPER (Dasigi et al., NAACL 2021): document-grounded questions with supporting evidence and separate answer review. https://aclanthology.org/2021.naacl-main.365/
- RAGAs (Es et al., EACL 2024): distinguish context quality, answer quality and faithfulness. https://aclanthology.org/2024.eacl-demo.16/

No third-party dataset records or code have been imported. No external metric or benchmark has been executed.

## Reproduce checks
After extracting, run: python quality/validate.py /path/to/Doc-QA-Portfolio-Demo-v0.2.zip
Python 3.8+ standard library is sufficient. The validator only reads the archive. Integrity and schema checks do not substitute for semantic or reviewer acceptance.
