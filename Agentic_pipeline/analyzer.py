import json

def analyzer_agent(sprint):
    issues = sprint.get("issues", [])
    prs = sprint.get("prs", [])
    commits = sprint.get("commits", [])

    summary = []

    summary.append(f"Sprint ID: {sprint.get('sprint_id')}")
    summary.append(f"Start: {sprint.get('start_date')}")
    summary.append(f"End: {sprint.get('end_date')}")

    summary.append(f"Total Commits: {len(commits)}")
    summary.append(f"Total Issues: {len(issues)}")
    summary.append(f"Total PRs: {len(prs)}")

    # Insights
    if len(prs) == 0:
        summary.append("⚠️ No PR activity detected")
    if len(issues) == 0:
        summary.append("⚠️ No issue tracking detected")

    if len(commits) > 50:
        summary.append("🚀 Very high development activity")
    elif len(commits) > 10:
        summary.append("⚙️ Moderate development activity")
    else:
        summary.append("🐢 Low development activity")

    return "\n".join(summary)


# LOAD DATA
with open("data/Mintplex-Labs_anything-llm_sprints.json") as f:
    data = json.load(f)

# TEST MULTIPLE SPRINTS
for i in range(3):
    print("\n--- Sprint Analysis ---\n")
    print(analyzer_agent(data[i]))