from langchain_core.runnables import (
    RunnableLambda,
    RunnableBranch
)

from agents import (
    classifier_chain,
    tech_writer,
    general_writer
)

def prepare_routing(inputs):

    topic = inputs["topic"]
    language = inputs["language"]

    category = classifier_chain.invoke({
        "topic": topic
    }).strip().lower()

    if category not in ["tech", "general"]:
        raise ValueError(f"Invalid category: {category}")

    return {
        "topic": topic,
        "language": language,
        "category": category
    }


router = RunnableBranch(
    (
        lambda x: x["category"] == "tech",
        tech_writer
    ),
    general_writer
)

linkedin_agent = (
    RunnableLambda(prepare_routing)
    | RunnableLambda(
        lambda x: {
            **x,
            "post": router.invoke(x)
        }
    )
)