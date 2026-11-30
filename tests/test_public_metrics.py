import json
from pathlib import Path


ROOT = Path(__file__).parents[1]


def test_final_metrics_reconcile_with_source_workbook():
    metrics = json.loads((ROOT / "data" / "metrics.json").read_text(encoding="utf-8"))
    assert metrics == {
        "prompt_instances": 60,
        "model_responses": 120,
        "evaluation_runs": 2,
        "evaluation_records": 240,
        "pairwise_comparisons": 60,
        "dimension_scores": 1200,
    }


def test_readme_describes_bilingual_evaluation_templates():
    readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
    for term in ("english", "mandarin", "reference answers", "blind", "pairwise", "template"):
        assert term in readme, f"README should describe {term}"
