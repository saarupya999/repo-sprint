# utils.py

def extract_label(text):
    """
    Extracts Yes/No → 1/0
    """
    text = text.lower()

    if "yes" in text:
        return 1
    elif "no" in text:
        return 0
    else:
        return -1


def print_sprint_result(i, pred, true):
    print(f"\nSprint {i}")
    print(f"Prediction: {pred} | Ground Truth: {true}")


def rule_based_label(sprint):
    """
    Simple ground truth logic
    """
    issues = sprint.get("issues", [])
    prs = sprint.get("prs", [])

    if len(prs) < len(issues):
        return 1  # at risk
    return 0