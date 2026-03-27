from models.llm import call_llm
import re

def planner_agent(topic):
    prompt = f"""
    Break the topic into 5-7 PPT slide titles.
    Topic: {topic}

    Return as:
    1. Title
    2. Title
    """
    result = call_llm(prompt)
    cleaned = []
    for line in result.split("\n"):
        line = line.strip()
        if line:
            line = re.sub(r'^\d+\.\s*', '', line)  # remove numbering
            line = line.replace("*", "")  # remove markdown
            cleaned.append(line)

    return cleaned