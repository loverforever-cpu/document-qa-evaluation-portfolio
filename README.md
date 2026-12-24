# Document QA Evaluation Portfolio

**Evidence-grounded evaluation datasets for document question-answering systems.**

This portfolio demonstrates how to turn source documents into independently reviewable test items, with answer criteria, traceable references, and structured quality checks. It is a sample workflow for prospective fixed-scope evaluation projects, not a paid client engagement.

## Explore the two examples

| Case | Scope | What it demonstrates |
|---|---|---|
| [Synthetic demo v0.2](cases/synthetic-demo/README.md) | Two fictional English documents; 14 questions (2 for each of seven categories) | Standardized question generation, 32 evidence references, 34 required answer criteria, blind evaluation and four diagnostic challenge designs |
| [Real-source pilot v1](cases/real-source-pilot/README.md) | Public BLS employment report, original PDF physical pages 1–7 and 18; 7 questions | Actual statistical tables, units, cross-page evidence, date/period and conditional interpretation; 16 evidence locators, 12 verified table cells and 21 grading criteria |

### Example: answer correctness is not sufficient

In the BLS pilot, the reported unemployed population rises from 6,984 thousand in October 2024 to 7,145 thousand in November 2024. The difference is 161 thousand people, not 161 people. The answer and its original table row, column, units and time period must all agree.

## How the evaluation works

1. Preserve the source document and exact locations.
2. Create seven question categories: summarization, geographical location, comparison, fact-based, multi-hop, reasoning and contextual.
3. Provide a reference answer, source evidence and item-specific acceptance criteria, including equivalent wording and common unsupported claims.
4. Run each question separately with source material, keeping the answers and evidence key out of the evaluated system's input.
5. Grade answer correctness and evidence sufficiency separately. Record ambiguous, unsupported and failed cases; never convert a missing result to a success.
6. Revalidate the final dataset and record human review and actual effort.

## Files and downloads

- [Synthetic question-only input](cases/synthetic-demo/questions/QUESTIONS.md) | [Annotated examples](cases/synthetic-demo/gold/ANNOTATED_EXAMPLES.md) | [JSON data](cases/synthetic-demo/gold/dataset.json) | [ZIP download](downloads/Doc-QA-Portfolio-Demo-v0.2.zip)
- [Real-document question-only input](cases/real-source-pilot/questions/QUESTIONS.md) | [Annotated examples](cases/real-source-pilot/gold/ANNOTATED_EXAMPLES.md) | [JSON data](cases/real-source-pilot/gold/dataset.json) | [ZIP download](downloads/Doc-QA-Real-Source-Pilot-v1.zip)
- [Attribution and use limitations](NOTICES.md)

Both included ZIPs have passed structural and integrity checks. Reproduce them with Python 3.8+ standard library:

```sh
python cases/synthetic-demo/quality/validate.py downloads/Doc-QA-Portfolio-Demo-v0.2.zip
python cases/real-source-pilot/quality/validate.py downloads/Doc-QA-Real-Source-Pilot-v1.zip
```

## Current review status

These are AI-assisted portfolio prototypes, **awaiting independent human review and owner timing**. The original BLS report was inspected through its official online version; the archive links to the PDF rather than redistributing unverified bytes. No actual client work, production accuracy, benchmark superiority, model-run scores, or human labor time is claimed. The study is deliberately compact and not evidence of performance on arbitrary documents.

Source: U.S. Bureau of Labor Statistics, *The Employment Situation — November 2024*, published December 6, 2024, USDL-24-2477. [Official PDF](https://www.bls.gov/news.release/archives/empsit_12062024.pdf).
