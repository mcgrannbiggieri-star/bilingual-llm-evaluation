import csv
import json
import sys
from pathlib import Path

from openpyxl import Workbook

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from export_public_data import build_public_data


def write_sheet(workbook, name, headers, rows):
    sheet = workbook.create_sheet(name)
    sheet.append(headers)
    for row in rows:
        sheet.append(row)


def make_fixture(path: Path):
    workbook = Workbook()
    workbook.remove(workbook.active)
    write_sheet(
        workbook,
        "Prompt References",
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
        [["P1", "QA", "sample", "English prompt", "中文提示", "reference", "constraints", "v1"]],
    )
    write_sheet(
        workbook,
        "Raw Responses",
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
            "conversation_url",
            "collection_timestamp",
        ],
        [
            [
                f"R{i}",
                f"PAIR-{(i - 1) // 2 + 1}",
                "P1",
                "QA",
                "EN" if i < 3 else "ZH",
                "prompt",
                "Model",
                "snapshot",
                f"response {i}",
                "private-url",
                "private-time",
            ]
            for i in range(1, 5)
        ],
    )
    evaluation_headers = [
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
    ]
    for run in (1, 2):
        write_sheet(
            workbook,
            f"Evaluation Run {run}",
            evaluation_headers,
            [
                [
                    f"RUN-{run}",
                    f"BR-{i}",
                    f"PAIR-{(i - 1) // 2 + 1}",
                    "P1",
                    "QA",
                    "EN" if i < 3 else "ZH",
                    4,
                    4,
                    4,
                    4,
                    4,
                    "NONE",
                    "",
                    "none",
                    "clear rationale",
                    "high",
                ]
                for i in range(1, 5)
            ],
        )
    write_sheet(
        workbook,
        "Pair Preferences",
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
        [
            ["RUN-2", "PAIR-1", "P1", "QA", "EN", "BR-1", "BR-2", "A", "reason", "high"],
            ["RUN-2", "PAIR-2", "P1", "QA", "ZH", "BR-3", "BR-4", "B", "reason", "high"],
        ],
    )
    write_sheet(
        workbook,
        "Rubric",
        ["dimension", "score", "anchor"],
        [
            [name, 4, "strong"]
            for name in [
                "accuracy",
                "instruction_following",
                "relevance_completeness",
                "reasoning_quality",
                "language_professionalism",
            ]
        ],
    )
    write_sheet(
        workbook,
        "Error Taxonomy",
        ["code", "label", "definition"],
        [["NONE", "No material error", "Meets the rubric"]],
    )
    workbook.save(path)


def test_exported_files_exclude_private_columns_and_reconcile_metrics(tmp_path):
    workbook = tmp_path / "study.xlsx"
    output = tmp_path / "public"
    make_fixture(workbook)

    metrics = build_public_data(workbook, output)

    headers = next(csv.reader((output / "responses.csv").open(encoding="utf-8")))
    assert "conversation_url" not in headers
    assert "collection_timestamp" not in headers
    assert metrics == {
        "prompt_instances": 2,
        "model_responses": 4,
        "evaluation_runs": 2,
        "evaluation_records": 8,
        "pairwise_comparisons": 2,
        "dimension_scores": 40,
    }
    assert json.loads((output / "metrics.json").read_text(encoding="utf-8")) == metrics


def test_exporter_rejects_missing_allowlisted_columns(tmp_path):
    workbook_path = tmp_path / "broken.xlsx"
    workbook = Workbook()
    workbook.active.title = "Prompt References"
    workbook.active.append(["prompt_id"])
    workbook.save(workbook_path)

    try:
        build_public_data(workbook_path, tmp_path / "out")
    except ValueError as exc:
        assert "missing required sheet" in str(exc).lower() or "missing columns" in str(exc).lower()
    else:
        raise AssertionError("Exporter must reject an incomplete workbook")
