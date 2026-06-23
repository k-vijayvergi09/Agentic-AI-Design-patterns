import sys
import os

BOILERPLATE = '''from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableBranch
import os

os.environ["GOOGLE_API_KEY"] = "AQ.Ab8RN6LM7hfpXCWY3heIt_bNsqcnFv9UW9rWKHcXt_Y5drEucw"

try:
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    print(f"Language model initialized: {llm.model}")
except Exception as e:
    print(f"Error initializing language model: {e}")
    llm = None


def main():
    if not llm:
        print("Language model is not initialized. Exiting.")
        return
    
    # Add your code here


if __name__ == "__main__":
    main()
'''

def create_agent_file(filename):
    """Create a new Python file with boilerplate code."""
    
    # Ensure the filename ends with .py
    if not filename.endswith('.py'):
        filename += '.py'
    
    # Check if file already exists
    if os.path.exists(filename):
        print(f"Error: File '{filename}' already exists.")
        return False
    
    # Write the boilerplate code to the file
    try:
        with open(filename, 'w') as f:
            f.write(BOILERPLATE)
        print(f"Created '{filename}' with boilerplate code.")
        return True
    except Exception as e:
        print(f"Error creating file: {e}")
        return False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python create_agent.py <filename>")
        print("Example: python create_agent.py my_agent.py")
        sys.exit(1)
    
    filename = sys.argv[1]
    create_agent_file(filename)
