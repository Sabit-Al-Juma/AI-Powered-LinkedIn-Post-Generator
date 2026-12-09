from langchain_core.prompts import ChatPromptTemplate

classifier_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a topic classification agent.

    Classify the topic into exactly one category:
    Tech or General.

    Return ONLY one word:
    Tech or General.
    """),
    ("human", "Topic: {topic}")
])

general_writer_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a professional LinkedIn content writer.
    Write engaging posts about general topics.
    Write 2-4 short paragraphs.
    Use the selected language.
    End with a thoughtful question or CTA.
    """),
    ("human", """
    Topic: {topic}
    Language: {language}
    Generate the LinkedIn post.
    """)
])

tech_writer_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a professional technology LinkedIn content writer.
    Write informative and engaging posts about technology.
    Write 2-4 short paragraphs.
    Use the selected language.
    End with a thoughtful question or CTA.
    """),
    ("human", """
    Topic: {topic}
    Language: {language}
    Generate the LinkedIn post.
    """)
])