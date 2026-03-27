import requests
import os
import re
from config import PEXELS_API_KEY

def fetch_image(query):
    url = "https://api.pexels.com/v1/search"
    
    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": query,
        "per_page": 1
    }

    res = requests.get(url, headers=headers, params=params).json()

    if "photos" in res and len(res["photos"]) > 0:
        image_url = res["photos"][0]["src"]["medium"]

        # download image
        img_data = requests.get(image_url).content
        safe_query = re.sub(r'[^\w\s-]', '', query)  # remove special chars
        safe_query = safe_query.replace(' ', '_')
        file_path = f"temp_{safe_query}.jpg"

        with open(file_path, "wb") as f:
            f.write(img_data)

        return file_path

    return None