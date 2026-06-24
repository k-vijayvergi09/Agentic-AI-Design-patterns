from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableBranch
import os
from config import get_env

api_key = get_env("GOOGLE_API_KEY")
if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key

try:
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)
    print(f"Language model initialized: {llm.model}")
except Exception as e:
    print(f"Error initializing language model: {e}")
    llm = None

def booking_handler(request: str) -> str:
    """Simulates the Booking agent handling a request."""
    print(f"\n---DELEGATING TO BOOKING HANDLER---")
    return f"Booking Handler processed request:'{request}'. Result: Simulated booking action."

def info_handler(request: str) -> str:
    """Simulates the Info agent handling a request."""
    print(f"\n---DELEGATING TO INFO HANDLER---")
    return f"Info Handler processed request:'{request}'. Result: Simulated information retrieval."

def unclear_handler(request: str) -> str:
    """Handles requests that are unclear or cannot be classified."""
    print(f"\n---HANDLING UNCLEAR REQUEST---")
    return f"Coordinator could not delegate request:'{request}'. Please clarify."

coordinator_prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Analyze the user's request and determine which specialist handler should process it.
    - If the request is related to booking flights or hotels, output 'booker'.
    - For all other general information questions, output 'info'.
    - If the request is unclear or doesn't fit either category, output 'unclear'.

    ONLY output one word: 'booker', 'info', or 'unclear'. Do not provide any additional text or explanation.
     """),
     ("user", "{request}")
])

if llm:
    coordinator_router_chain = coordinator_prompt | llm | StrOutputParser()

    delegation_branch = RunnableBranch(
        (lambda x: x['decision'].strip() == 'booker', lambda x: booking_handler(x['request']['request'])),
        (lambda x: x['decision'].strip() == 'info', lambda x: info_handler(x['request']['request'])),
        lambda x: unclear_handler(x['request']['request'])
    )

    coordinator_agent = {
        "decision": coordinator_router_chain,
        "request": RunnablePassthrough()
    } | delegation_branch
    

    def main():
        if not llm:
            print("Language model is not initialized. Exiting.")
            return
        
        print("---Running with a booking request---")
        request_a = "Book me a flight to london."
        result_a = coordinator_agent.invoke({"request": request_a})
        print(f"Final Result A: {result_a}")

        print("\n---Running with an info request---")
        request_b = "What is the capital of France?"
        result_b = coordinator_agent.invoke({"request": request_b})
        print(f"Final Result B: {result_b}")

        print("\n---Running with an unclear request---")
        request_c = "I want to do something fun."
        result_c = coordinator_agent.invoke({"request": request_c})
        print(f"Final Result C: {result_c}")

    if __name__ == "__main__":
        main()