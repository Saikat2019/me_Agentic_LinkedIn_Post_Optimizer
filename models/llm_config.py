from langchain_openai import ChatOpenAI

intent_classifier_llm = ChatOpenAI(
    model='gpt-4.1-mini',
    temperature=0.0,
)

generator_llm = ChatOpenAI(
    model='gpt-4.1',
    temperature=0.6,
)

evaluator_llm = ChatOpenAI(
    model='gpt-4.1-mini',
    temperature=0.0,
)

optimizer_llm = ChatOpenAI(
    model='gpt-4.1-mini',
    temperature=0.1,
)

change_summary_llm = ChatOpenAI(
    model='gpt-4.1-mini',
    temperature=0.0,
)