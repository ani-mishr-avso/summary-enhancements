import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from utils.config_loader import load_config

load_dotenv()
config = load_config()


def load_llm_client(module_name: str) -> ChatGroq:
    """
    Load a LLM client from the config.

    Args:
        module_name (str): The name of the module to load.

    Returns:
        ChatGroq: The LLM client.
    """
    return ChatGroq(
        model_name=config[module_name]['model_name'],
        temperature=config[module_name]['temperature'],
        api_key=os.getenv("GROQ_API_KEY")
    )