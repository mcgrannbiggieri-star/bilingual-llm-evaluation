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


def test_readme_matches_public_metrics_and_disclosures():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    metrics = json.loads((ROOT / "data" / "metrics.json").read_text(encoding="utf-8"))
    for value in metrics.values():
        assert str(value) in readme
    for phrase in [
        "Independent portfolio study",
        "AI-assisted evaluation",
        "instruction following",
        "factuality",
        "relevance",
        "safety",
        "language quality",
        "Reproduce",
    ]:
        assert phrase.lower() in readme.lower()
    assert "120 prompt pairs" not in readme.lower()
    assert "240 AI responses" not in readme
