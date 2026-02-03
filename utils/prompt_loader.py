from langchain_core.prompts import ChatPromptTemplate

from utils.config_loader import PROMPTS_DIR


def load_prompt_template(prompt_name: str) -> ChatPromptTemplate:
    """
    Load a prompt template from the prompts directory.
    
    Args:
        prompt_name (str): The name of the prompt template.
    Returns:
        ChatPromptTemplate: The prompt template.
    """
    prompt_path = PROMPTS_DIR / f"{prompt_name}.md"
    with open(prompt_path, "r") as f:
        template = f.read()
    return ChatPromptTemplate.from_template(template)