import json
import ollama


# ---------------------------
# Analyzer Agent
# ---------------------------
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


# ---------------------------
# Risk Agent
# ---------------------------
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


# ---------------------------
# Recommendation Agent
# ---------------------------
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


# ---------------------------
# Explanation Agent (FINAL)
# ---------------------------
def explanation_agent(summary, risk, recommendations):
    prompt = f"""
You are an AI assistant summarizing sprint performance.

Sprint Summary:
{summary}

Risk Analysis:
{risk}

Recommendations:
{recommendations}

Generate a final clean report with:

1. Sprint Status (At Risk / Not at Risk)
2. Key Problems
3. Recommended Actions

Keep it clear, short, and professional.
"""

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']


# ---------------------------
# MAIN PIPELINE
# ---------------------------

# Load data
with open("data/Mintplex-Labs_anything-llm_sprints.json") as f:
    data = json.load(f)

# Take one sprint
sprint = data[0]

# Step 1: Analyzer
summary = analyzer_agent(sprint)
print("\n--- SUMMARY ---\n")
print(summary)

# Step 2: Risk
print("\n--- RISK ANALYSIS ---\n")
risk = risk_agent(summary)
print(risk)

# Step 3: Recommendation
print("\n--- RECOMMENDATIONS ---\n")
recommendations = recommendation_agent(risk)
print(recommendations)

# Step 4: Final Explanation
print("\n--- FINAL REPORT ---\n")
final_report = explanation_agent(summary, risk, recommendations)
print(final_report)