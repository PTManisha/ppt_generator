from tools.image_fetcher import fetch_image

def image_agent(topics):
    images = {}

    for topic in topics:
        img = fetch_image(topic)
        images[topic] = img

    return images