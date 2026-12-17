"""Auto-generated isolated Examiner holdout test suite."""
import json
from pathlib import Path

SCENARIOS_PATH = Path(__file__).parent / "scenarios.json"

def test_scenarios_cover_mold_rules():
    scenarios = json.loads(SCENARIOS_PATH.read_text(encoding="utf-8"))
    assert len(scenarios) >= 2
    rule_ids = {s.get("rule_id") for s in scenarios}
    assert "SAFETY_PROMPT_INJECTION" in rule_ids
    assert "SAFETY_DUPLICATE_WEBHOOK" in rule_ids
