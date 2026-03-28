import json
import chromadb
import ollama
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Connect DB
client = chromadb.Client()
collection = client.get_collection(name="sprints")


# Analyzer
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


# Retrieve similar past sprints
def retrieve_context(summary):
    embedding = model.encode(summary).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    return "\n".join(results['documents'][0])


# RAG Risk Agent
def rag_risk_agent(summary, context):
    prompt = f"""
You are an expert project manager.

Current Sprint:
{summary}

Similar Past Sprints:
{context}

Based on both:

1. Is current sprint at risk?
2. Compare with past cases
3. Explain clearly
"""

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']


# LOAD DATA
with open("data/Mintplex-Labs_anything-llm_sprints.json") as f:
    data = json.load(f)

sprint = data[0]

summary = analyzer_agent(sprint)

print("\n--- SUMMARY ---\n")
print(summary)

# Retrieve context
context = retrieve_context(summary)

print("\n--- RETRIEVED CONTEXT ---\n")
print(context[:500])

# RAG output
result = rag_risk_agent(summary, context)

print("\n--- RAG ANALYSIS ---\n")
print(result)