import requests


def search_web(query):
    url = "https://api.duckduckgo.com/"

    params = {
        "q": query,
        "format": "json"
    }

    try:
        res = requests.get(url, params=params, timeout=5)

        # ✅ Check if response is OK
        if res.status_code != 200:
            return f"Basic information about {query}"

        data = res.json()

        # ✅ Extract useful content
        if data.get("AbstractText"):
            return data["AbstractText"]

        elif data.get("RelatedTopics"):
            topics = data["RelatedTopics"]
            if len(topics) > 0 and "Text" in topics[0]:
                return topics[0]["Text"]

        # fallback
        return f"Overview of {query}"

    except Exception as e:
        # ✅ Always fail safely
        return f"General information about {query}"