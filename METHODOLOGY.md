# Methodology

## Study structure

Each source task is written in English and Mandarin and includes a reference answer and a checklist for the task's constraints. The review templates reserve two candidate slots per language for each task.

The scoring templates use the same five dimensions in both review passes.

1. Factuality and accuracy
2. Instruction following
3. Relevance and completeness
4. Reasoning quality
5. Language professionalism

The pairwise review template matches candidates for the same prompt and language and provides fields for the preference, rationale, and confidence.

## Review controls

- Candidate identity is represented by blind response identifiers during scoring.
- Rubric anchors define expected score meaning.
- Error tags separate the primary issue, secondary issue, and severity.
- Rationales explain the evidence behind scores and preferences.
- A second pass supports consistency checks and calibration review.

## Publication controls

`scripts/export_public_data.py` uses explicit sheet and field allowlists. It excludes collection URLs, timestamps, screenshots, collector notes, local paths, and the locked model-to-response mapping. The public response, score, and preference fields are blank. The exporter computes `data/metrics.json` from the exported rows, including the number of scoring fields available across the review templates.

## Reproduction contract

Given a workbook with the same schema, the exporter produces stable UTF-8 CSV files and sorted JSON metrics. Tests verify the privacy boundary, required schema, and reconciliation of exported row counts.
