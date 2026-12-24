# Real document QA evaluation | BLS source pilot v1

Purpose: a seven-item professional work-sample pilot using a real historical source rather than author-created text. One primary question for each requested category: summarization, geographic location, comparison, fact retrieval, multi-hop, logical reasoning and contextual interpretation. This is an AI-assisted portfolio sample, not a client deliverable, production accuracy claim or completed human review.

## Source
U.S. Bureau of Labor Statistics, The Employment Situation - November 2024, archived release USDL-24-2477, December 6, 2024. Link: https://www.bls.gov/news.release/archives/empsit_12062024.pdf

Original physical pages permitted: 1-7 and 18 of 39. Use this historical vintage, not subsequent revisions. These eight pages were visually inspected in the official online PDF and checked with its text extraction. Direct original-byte retrieval: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)>. PDF bundled: no; use source/SOURCE_README.md for official deep links and page scope. No source reconstruction is presented as an original.

## Deliverables
- source/: original-release identity, scope, access status, public-domain policy and exact original page links.
- questions/: independent question-only JSON and Markdown, and blank owner response/timing template.
- gold/dataset.json: seven machine-readable answers, evidence identifiers, source page/paragraph/table/row/column locators, structured cells where applicable, rationale and point-level grading.
- gold/ANNOTATED_EXAMPLES.md: readable examiner copy.
- gold/challenge_examples.json: four constructed, unexecuted stress cases outside the seven primary items.
- quality/: AI evidence-check log, pending owner acceptance and time template, preparation timing metadata, standard-library validator.
- SHA256SUMS.txt: per-file integrity manifest.

## Evaluation
Supply only the official source pages and question-only input. Do not feed gold, editorial notes or other answers into an evaluation prompt. Cite physical PDF page and exact evidence location, preserve table units and vintage, and accept faithful equivalent wording. Separate semantic correctness from evidence sufficiency and requested output format. Challenge cases are test designs, not observed results or an accuracy score.

## Limitations and acceptance
This pilot demonstrates annotation of real tables, narrative and footnotes; it is not a measured model run, exhaustive test of this report, scan/OCR robustness study, or proof of throughput. AI semantic/editorial review and structural checks are distinct from independent human review. Human results and actual owner labor are pending/NA. See quality/OWNER_REVIEW_TEMPLATE.md.

The source is credited to BLS under its public-domain publishing policy: https://www.bls.gov/bls/linksite.htm. The questions, rubrics and hypothetical stress cases are freshly authored annotations. No third-party benchmark material is copied and no BLS endorsement is implied.

Reproduce archive checks after extraction: python quality/validate.py /path/to/Doc-QA-Real-Source-Pilot-v1.zip
