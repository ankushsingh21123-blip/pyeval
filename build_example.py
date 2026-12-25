"""Refresh the inspectable results using only the bundled, trusted examples."""
import json
from pathlib import Path
from pyeval import evaluate

if __name__ == "__main__":
    docs = Path(__file__).parent / "docs"
    tasks, answers = [json.loads((docs/path).read_text(encoding="utf-8-sig"))
                      for path in ("tasks.json", "answers.json")]
    data = evaluate(tasks, answers)
    for row, answer in zip(data, answers):
        row["code"] = answer["code"]
        for case in row["cases"]:
            case.pop("trace", None)  # do not publish temporary filesystem paths
    (docs/"results.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
