from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.content_writer import content_agent
from agents.image_agent import image_agent
from agents.ppt_agent import ppt_agent
def generate_ppt(topic):
    print("Planning...")
    topics = planner_agent(topic)

    print("Researching...")
    research = researcher_agent(topics)

    print("Writing content...")
    slides = content_agent(research)

    print("Fetching images...")
    images = image_agent(topics)

    print("Generating PPT...")
    file_path = ppt_agent(slides, images,topic)

    return file_path