from models.llm import call_llm

def content_agent(research_data):
    slides = []

    for title, content in research_data.items():
        prompt = f"""
Convert into 4 short bullet points (max 8 words each).

Title: {title}
Content: {content}
"""

        bullets = call_llm(prompt)

        slides.append({
            "title": title,
            "content": bullets
        })

    return slides