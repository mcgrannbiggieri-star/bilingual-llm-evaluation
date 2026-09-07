# Bilingual LLM Evaluation

An **independent portfolio study** demonstrating a publication-safe, auditable workflow for bilingual LLM response evaluation. The study uses AI-assisted evaluation as a first pass, followed by a second scoring pass, pairwise comparison, and traceable reviewer rationales.

> **Publication context (August 2026):** This repository was published as part of a curated, privacy-safe portfolio release. Its GitHub creation date records the public release, not when every underlying task was performed.

## Verified scope

| Evidence unit | Count |
|---|---:|
| Prompt instances (30 source tasks × English and Chinese) | 60 |
| Model responses | 120 |
| Evaluation runs | 2 |
| Evaluation records | 240 |
| Pairwise comparisons | 60 |
| Dimension-level scores | 1,200 (`1200` in metrics JSON) |

Each prompt instance has two candidate responses. Every response is reviewed in two scoring runs across five rubric dimensions: factuality/accuracy, instruction following, relevance and completeness, reasoning quality, and language quality. Safety issues are recorded through the error taxonomy and reviewer rationale where applicable.

The study contains 120 unique model responses. Reviewing each response in two independent evaluation runs produces 240 evaluation records and 1,200 dimension-level scores; these are review actions, not 240 unique responses.

## What this demonstrates

- Controlled bilingual prompt and response organization
- Blind response identifiers and rubric-based scoring
- Pairwise preference ranking with written rationales
- Error taxonomy, severity labeling, and calibration-ready records
- Explicit separation of source evidence, reviewer judgment, and aggregate claims
- Privacy-first exports based on field allowlists

## Repository map

- `data/prompts.csv` — prompt references and bilingual variants
- `data/responses.csv` — publication-safe candidate responses
- `data/evaluation_run_1.csv` and `data/evaluation_run_2.csv` — two review passes
- `data/pair_preferences.csv` — pairwise choices and rationales
- `data/rubric.csv` and `data/error_taxonomy.csv` — evaluation definitions
- `data/metrics.json` — machine-readable source for every headline count
- `scripts/export_public_data.py` — deterministic allowlist exporter
- `METHODOLOGY.md` and `LIMITATIONS.md` — study design and boundaries

## Reproduce

Use Python 3.11+ and a source workbook with the documented sheet schema:

```bash
python -m pip install -r requirements.txt
python scripts/export_public_data.py --workbook path/to/study.xlsx --output data
python -m pytest tests -v
```

The exporter never reads the locked model mapping sheet and excludes private collection URLs and timestamps. Public metrics are computed from the exported records, not typed manually.

## Disclosure

This is an independent portfolio study, not client work or a claim of production deployment. AI-assisted evaluation supported the review workflow; the repository exists to show evaluation design, data quality controls, and reproducible evidence handling.

## License

Code and original documentation are released under the MIT License. The example study records are provided for portfolio review and methodological inspection.
