import asyncio
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable, RunnableParallel, RunnablePassthrough
import os
from config import get_env

api_key = get_env("GOOGLE_API_KEY")
if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key

try:
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    print(f"Language model initialized: {llm.model}")
except Exception as e:
    print(f"Error initializing language model: {e}")
    llm = None

# -- Independent chains --

summarize_chain: Runnable = ChatPromptTemplate.from_messages([
    ("system", "Summarize the following topic concisely."),
    ("user", "{topic}")
]) | llm | StrOutputParser()

questions_chain: Runnable = (ChatPromptTemplate.from_messages([
    ("system", "Generate 3 interesting questions about the following topic."),
    ("user", "{topic}")
]) | llm | StrOutputParser())

terms_chain: Runnable = (ChatPromptTemplate.from_messages([
    ("system", "List 5-10 key terms from the following topic, separated by commas."),
    ("user", "{topic}")
]) | llm | StrOutputParser())


# -- Parallel + synthesis chain --

map_chain = RunnableParallel(
    {
        "summary": summarize_chain,
        "questions": questions_chain,
        "key_terms": terms_chain,
        "topic": RunnablePassthrough()
    }
)

synthesis_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Based on the following information:
    Summary: {summary}
    Related Questions: {questions}
    Key Terms: {key_terms}
    Synthesize a comprehensive answer.
    """),
    ("user", "Original Topic: {topic}")
])

full_parallel_chain = map_chain | synthesis_prompt | llm | StrOutputParser()

async def run_parallel_Example(topic: str)-> None:
    """Asynchronously invokes the parallel chain with a given topic and prints the result.
    
    Args:
        topic: The input topic to be processed by the LangChain chains.
    """

    if not llm:
        print("Language model is not initialized. Exiting.")
        return

    print(f"\n --- Running Parallel LangChain Example for topic: '{topic}' ---")
    try:
        response = await full_parallel_chain.ainvoke(topic)
        print(f"Result: {response}")
    except Exception as e:
        print(f"An error occurred: {e}")



if __name__ == "__main__":
    test_topic = "The impact of artificial intelligence on modern healthcare."
    asyncio.run(run_parallel_Example(test_topic))
