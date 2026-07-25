from crewai import LLM
import os
from dotenv import load_dotenv

load_dotenv()

ollama_model_name = os.getenv("OLLAMA_MODEL", "llama3.2")
base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# CrewAI-এর জন্য LLM ইনস্ট্যান্স তৈরি
local_llm = LLM(
    model=f"ollama/{ollama_model_name}",
    base_url=base_url
)