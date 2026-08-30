from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from openpyxl import load_workbook


SHEETS = {
    "Prompt References": (
        "prompts.csv",
        [
            "prompt_id",
            "category",
            "short_name",
            "english_prompt",
            "chinese_prompt",
            "reference_answer",
            "constraint_checklist",
            "prompt_version",
        ],
    ),
    "Raw Responses": (
        "responses.csv",
        [
            "response_id",
            "pair_key",
            "prompt_id",
            "category",
            "language",
            "prompt_text",
            "model_display_name",
            "model_version_note",
            "response_text",
        ],
    ),
    "Evaluation Run 1": (
        "evaluation_run_1.csv",
        [
            "evaluation_run_id",
            "blind_response_id",
            "pair_key",
            "prompt_id",
            "category",
            "language",
            "accuracy",
            "instruction_following",
            "relevance_completeness",
            "reasoning_quality",
            "language_professionalism",
            "primary_error_tag",
            "secondary_error_tag",
            "error_severity",
            "rationale",
            "confidence",
        ],
    ),
    "Evaluation Run 2": (
        "evaluation_run_2.csv",
        [
            "evaluation_run_id",
            "blind_response_id",
            "pair_key",
            "prompt_id",
            "category",
            "language",
            "accuracy",
            "instruction_following",
            "relevance_completeness",
            "reasoning_quality",
            "language_professionalism",
            "primary_error_tag",
            "secondary_error_tag",
            "error_severity",
            "rationale",
            "confidence",
        ],
    ),
    "Pair Preferences": (
        "pair_preferences.csv",
        [
            "evaluation_run_id",
            "pair_key",
            "prompt_id",
            "category",
            "language",
            "a_blind_response_id",
            "b_blind_response_id",
            "preference",
            "preference_rationale",
            "confidence",
        ],
    ),
    "Rubric": ("rubric.csv", ["dimension", "score", "anchor"]),
    "Error Taxonomy": ("error_taxonomy.csv", ["code", "label", "definition"]),
}


def _read_allowlisted_rows(workbook, sheet_name: str, fields: list[str]) -> list[dict]:
    if sheet_name not in workbook.sheetnames:
        raise ValueError(f"Missing required sheet: {sheet_name}")
    rows = workbook[sheet_name].iter_rows(values_only=True)
    try:
        headers = list(next(rows))
    except StopIteration as exc:
        raise ValueError(f"Sheet is empty: {sheet_name}") from exc
    missing = [field for field in fields if field not in headers]
    if missing:
        raise ValueError(f"Missing columns in {sheet_name}: {', '.join(missing)}")
    positions = [headers.index(field) for field in fields]
    public_rows = []
    for row in rows:
        if not any(value not in (None, "") for value in row):
            continue
        public_rows.append({field: row[index] for field, index in zip(fields, positions)})
    return public_rows


def _write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def build_public_data(workbook_path: Path, output_dir: Path) -> dict[str, int]:
    workbook = load_workbook(workbook_path, read_only=True, data_only=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    exported: dict[str, list[dict]] = {}
    for sheet_name, (filename, fields) in SHEETS.items():
        rows = _read_allowlisted_rows(workbook, sheet_name, fields)
        _write_csv(output_dir / filename, fields, rows)
        exported[sheet_name] = rows

    responses = exported["Raw Responses"]
    evaluation_rows = exported["Evaluation Run 1"] + exported["Evaluation Run 2"]
    metrics = {
        "prompt_instances": len({(row["prompt_id"], row["language"]) for row in responses}),
        "model_responses": len(responses),
        "evaluation_runs": sum(
            bool(exported[name]) for name in ("Evaluation Run 1", "Evaluation Run 2")
        ),
        "evaluation_records": len(evaluation_rows),
        "pairwise_comparisons": len(exported["Pair Preferences"]),
        "dimension_scores": len(evaluation_rows) * 5,
    }
    (output_dir / "metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Export publication-safe LLM evaluation data")
    parser.add_argument("--workbook", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    metrics = build_public_data(args.workbook, args.output)
    print(json.dumps(metrics, sort_keys=True))


if __name__ == "__main__":
    main()
