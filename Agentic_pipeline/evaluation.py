import json
import ollama

from metrics import accuracy, precision, recall, f1_score
from utils import extract_label, print_sprint_result, rule_based_label


def analyzer_agent(sprint):
    commits = sprint.get("commits", [])
    issues = sprint.get("issues", [])
    prs = sprint.get("prs", [])

    return f"""
Sprint Summary:
- Commits: {len(commits)}
- Issues: {len(issues)}
- PRs: {len(prs)}
"""


def risk_agent(summary):
    prompt = f"""
You are an expert project manager.

Analyze this sprint:

{summary}

Answer:
Is this sprint at risk? (Yes/No)
"""

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']


def evaluate(data, n=10):
    y_true = []
    y_pred = []

    for i, sprint in enumerate(data[:n]):
        summary = analyzer_agent(sprint)
        risk_output = risk_agent(summary)

        pred = extract_label(risk_output)
        true = rule_based_label(sprint)

        y_true.append(true)
        y_pred.append(pred)

        print_sprint_result(i, pred, true)

    results = {
        "accuracy": accuracy(y_true, y_pred),
        "precision": precision(y_true, y_pred),
        "recall": recall(y_true, y_pred),
        "f1_score": f1_score(y_true, y_pred)
    }

    return results


# MAIN
with open("data/Mintplex-Labs_anything-llm_sprints.json") as f:
    data = json.load(f)

results = evaluate(data, n=10)

print("\n====== FINAL METRICS ======")
for k, v in results.items():
    print(f"{k}: {v:.2f}")

# Save results
with open("evaluation_results.json", "w") as f:
    json.dump(results, f, indent=4)