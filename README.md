# Bilingual LLM Evaluation

> **Related experience:** Multi-turn chatbot response evaluation, April–November 2024.<br>**Bilingual portfolio study first published:** August 31, 2026.

An independent portfolio study with paired English and Mandarin business tasks, reference answers, and a workflow for assessing LLM responses.

> **Publication context (August 2026):** This repository was published as part of a curated, privacy-safe portfolio release. Its GitHub creation date records the public release.

## Tasks and scoring

Each task has an English prompt, a Mandarin prompt, a reference answer, and a checklist of constraints. For example, the retail margin task checks calculations and assumptions, while the customer email task checks tone, length, and how the response handles a shipping complaint.

The rubric provides score anchors for five dimensions.

- Factuality and accuracy
- Instruction following
- Relevance and completeness
- Reasoning quality
- Language quality and professionalism

## Review workflow

- Use blind response IDs to keep model identities out of the scoring records.
- Record rubric scores, error tags, severity, and a rationale for each judgment. The taxonomy covers issues such as unsupported claims, missed instructions, and safety or privacy failures.
- Use a second scoring pass to review consistency. In the pairwise review, record which answer better meets the same prompt and why.

The public release contains authored prompts, reference answers, rubric anchors, and blank templates for responses, scores, and preferences. The counts in `data/metrics.json` describe the template layout.

## Repository map

- [Prompts, reference answers, and constraint checklists](data/prompts.csv)
- [Scoring rubric](data/rubric.csv) and [error taxonomy](data/error_taxonomy.csv)
- [Response template](data/responses.csv), [first scoring pass](data/evaluation_run_1.csv), [second scoring pass](data/evaluation_run_2.csv), and [pairwise review template](data/pair_preferences.csv)
- [Python exporter](scripts/export_public_data.py), [methodology](METHODOLOGY.md), and [limitations](LIMITATIONS.md)

## Reproduce

Use Python 3.11+ and a source workbook with the documented sheet schema.

```bash
python -m pip install -r requirements.txt
python scripts/export_public_data.py --workbook path/to/study.xlsx --output data
python -m pytest tests -v
```

The exporter uses a sheet and column allowlist. It skips the locked model mapping sheet and excludes collection URLs and timestamps.

## License

Code and original documentation are released under the MIT License. The evaluation materials are provided for methodological inspection.
