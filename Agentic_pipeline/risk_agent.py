import json
import ollama

def analyzer_agent(sprint):
    issues = sprint.get("issues", [])
    prs = sprint.get("prs", [])
    commits = sprint.get("commits", [])

    return f"""
Sprint Summary:
- Total Commits: {len(commits)}
- Total Issues: {len(issues)}
- Total PRs: {len(prs)}
"""

def risk_agent(summary):
    prompt = f"""
You are an expert software project manager.

Analyze the sprint below:

{summary}

Consider:
- Low PR activity
- Lack of issue tracking
- High or low commit activity

Answer clearly:
1. Is this sprint at risk? (Yes/No)
2. Why?
3. Key risk factors
"""

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']


# LOAD DATA
with open("data/Mintplex-Labs_anything-llm_sprints.json") as f:
    data = json.load(f)

# TAKE ONE SPRINT
sprint = data[0]

summary = analyzer_agent(sprint)

print("\n--- SUMMARY ---\n")
print(summary)

print("\nStarting risk analysis...\n")

risk = risk_agent(summary)

print("LLM responded!\n")

print("\n--- RISK ANALYSIS ---\n")
print(risk)