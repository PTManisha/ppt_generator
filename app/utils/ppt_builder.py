from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import re
from pptx.dml.color import RGBColor

def get_theme_color(topic):
    topic = topic.lower()

    if "ai" in topic or "technology" in topic:
        return (0, 51, 102)  # dark blue
    elif "finance" in topic or "money" in topic:
        return (0, 153, 76)  # green
    elif "health" in topic:
        return (0, 153, 204)  # light blue
    elif "education" in topic:
        return (255, 140, 0)  # orange
    else:
        return (80, 80, 80)  # default gray
    


def apply_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*color)
def create_ppt(slides, images, topic):
    theme_color = get_theme_color(topic)
    prs = Presentation()

    # ---------------- COVER SLIDE ----------------
    cover_layout = prs.slide_layouts[6]  # blank
    slide = prs.slides.add_slide(cover_layout)
    apply_background(slide, theme_color)

    # Title
    title_box = slide.shapes.add_textbox(
        Inches(1), Inches(2), Inches(8), Inches(1.5)
    )
    title_tf = title_box.text_frame
    title_p = title_tf.paragraphs[0]
    title_p.text = topic
    title_p.font.color.rgb = RGBColor(255, 255, 255)
    title_p.font.size = Pt(44)
    title_p.font.bold = True
    title_p.alignment = PP_ALIGN.CENTER

    # Subtitle
    subtitle_box = slide.shapes.add_textbox(
        Inches(2), Inches(3.5), Inches(6), Inches(1)
    )
    subtitle_tf = subtitle_box.text_frame
    subtitle_p = subtitle_tf.paragraphs[0]
    subtitle_p.text = f"An AI-generated presentation on {topic}"
    subtitle_p.font.size = Pt(20)
    subtitle_p.font.color.rgb = RGBColor(255, 255, 255)
    subtitle_p.alignment = PP_ALIGN.CENTER

    # ---------------- CONTENT SLIDES ----------------
    for slide_data in slides:
        layout = prs.slide_layouts[5]
        s = prs.slides.add_slide(layout)
        apply_background(s, theme_color)

        # Title
        title_box = s.shapes.add_textbox(
            Inches(0.5), Inches(0.3), Inches(9), Inches(1)
        )
        title_tf = title_box.text_frame
        title_p = title_tf.paragraphs[0]
        title_p.text = slide_data["title"]
        title_p.font.size = Pt(30)
        title_p.font.bold = True
        title_p.alignment = PP_ALIGN.LEFT
        title_p.font.color.rgb = RGBColor(255, 255, 255)

        # Content (LEFT)
        content_box = s.shapes.add_textbox(
            Inches(0.5), Inches(1.3), Inches(5.5), Inches(4.5)
        )
        tf = content_box.text_frame
        tf.clear()

        points = slide_data["content"].split("\n")


        for i, point in enumerate(points):
            if point.strip():
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()

                # Clear paragraph
                p.text = ""

                # Split bold parts
                parts = re.split(r'(\*\*.*?\*\*)', point)

                for part in parts:
                    run = p.add_run()

                    if part.startswith("**") and part.endswith("**"):
                        run.text = part[2:-2]  # remove **
                        run.font.bold = True
                    else:
                        run.text = part

                    run.font.size = Pt(18)
                    run.font.color.rgb = RGBColor(255, 255, 255)

                p.alignment = PP_ALIGN.LEFT
                p.space_after = Pt(5)
        # Image (RIGHT)
        img_path = images.get(slide_data["title"])

        if img_path:
            s.shapes.add_picture(
                img_path,
                Inches(6.2),
                Inches(1.5),
                width=Inches(3.5),
                height=Inches(3)
            )

    output_path = "output/generated.pptx"
    prs.save(output_path)

    return output_path