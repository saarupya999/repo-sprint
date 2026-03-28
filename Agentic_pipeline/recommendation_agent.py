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


def recommendation_agent(risk_output):
    prompt = f"""
You are a senior engineering manager.

Based on this sprint risk analysis:

{risk_output}

Give:
1. 3–5 clear actionable recommendations
2. Keep it practical and concise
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

# PIPELINE
summary = analyzer_agent(sprint)

print("\n--- SUMMARY ---\n")
print(summary)

print("\n--- RISK ANALYSIS ---\n")
risk = risk_agent(summary)
print(risk)

print("\n--- RECOMMENDATIONS ---\n")
recommendations = recommendation_agent(risk)
print(recommendations)