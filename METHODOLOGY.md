# Methodology

## Study structure

Thirty source tasks were represented in English and Chinese, producing 60 prompt instances. Each instance contains two candidate model responses, for 120 responses in total.

Two evaluation runs scored every response on five dimensions:

1. Factuality and accuracy
2. Instruction following
3. Relevance and completeness
4. Reasoning quality
5. Language professionalism

This yields 240 evaluation records and 1,200 dimension-level scores. A separate table records one pairwise preference for each prompt instance, producing 60 comparisons.

## Review controls

- Candidate identity is represented by blind response identifiers during scoring.
- Rubric anchors define expected score meaning.
- Error tags separate the primary issue, secondary issue, and severity.
- Rationales explain the evidence behind scores and preferences.
- A second pass supports consistency checks and calibration review.

## Publication controls

`scripts/export_public_data.py` uses explicit sheet and field allowlists. It excludes collection URLs, timestamps, screenshots, collector notes, local paths, and the locked model-to-response mapping. Counts are regenerated from exported rows and saved to `data/metrics.json`.

## Reproduction contract

Given a workbook with the same schema, the exporter produces stable UTF-8 CSV files and sorted JSON metrics. Tests verify the privacy boundary, required schema, and reconciliation of public counts.
