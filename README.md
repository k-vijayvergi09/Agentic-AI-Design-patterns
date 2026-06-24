run this command:
pip install langchain langgraph google-cloud-aiplatform langchain-google-genai google-adk deprecated pydantic

Secrets setup
- Copy .env.example to .env and place your Google API key there.
- Keep .env local and uncommitted; it is ignored by git.
- The project reads GOOGLE_API_KEY from .env automatically via config.py.