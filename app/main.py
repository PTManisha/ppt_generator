from workflows.pipeline import generate_ppt

if __name__ == "__main__":
    topic = input("Enter PPT topic: ")

    file = generate_ppt(topic)

    print("\n✅ PPT Generated Successfully!")
    print("📂 File saved at:", file)