from tools.web_search import search_web

def researcher_agent(topics):
    data = {}
    for topic in topics:
        content = search_web(topic)
        data[topic] = content if content else f"Information about {topic}"
    return data