"""Dependency-light smoke test for the local enterprise workflow."""
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app.main as control

test_db = Path(tempfile.gettempdir()) / "enterprise_prompt_management_smoke.db"
if test_db.exists():
    test_db.unlink()
control.DB_PATH = test_db
control.init_db()

assert control.dashboard()["stats"]["prompts"] == 2
assert len(control.prompts()) == 2
assert control.evaluate(2, control.Action(actor="Prompt Engineer"))["score"] == 0.96
assert "approved" in control.approve(2, control.Action(actor="Reviewer"))["message"].lower()
assert "Staging" in control.release("Staging", 2, control.Action(actor="Reviewer"))["message"]
assert "Production" in control.rollback(1, control.Action(actor="Admin"))["message"]
assert control.observability()["summary"]["success_rate"] == 80
assert len(control.governance()["audit"]) >= 4
test_db.unlink()
print("Smoke workflow passed")
