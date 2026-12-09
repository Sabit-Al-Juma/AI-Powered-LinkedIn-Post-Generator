from config import llm
from prompts import (
    classifier_prompt,
    general_writer_prompt,
    tech_writer_prompt
)

from langchain_core.output_parsers import StrOutputParser

classifier_chain = (
    classifier_prompt
    | llm
    | StrOutputParser()
)

general_writer = (
    general_writer_prompt
    | llm
    | StrOutputParser()
)

tech_writer = (
    tech_writer_prompt
    | llm
    | StrOutputParser()
)