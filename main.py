from workflow import linkedin_agent

def generate_linkedin_post(topic, language):

    result = linkedin_agent.invoke({
        "topic": topic,
        "language": language
    })

    print("\nFINAL LINKEDIN POST\n")
    print(result["post"])

    return result


if __name__ == "__main__":

    generate_linkedin_post(
        topic="AI in Healthcare",
        language="English"
    )