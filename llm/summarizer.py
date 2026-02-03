from transcript_parser.models import TurnEntry
from transcript_parser.parser import format_transcript
from utils.config_loader import load_config
from utils.llm_client_loader import load_llm_client
from utils.prompt_loader import load_prompt_template


config = load_config()
SUMMARIZER_PROMPT_NAME = config['summarizer']['prompt_name']
llm_client = load_llm_client('summarizer')

prompt_template = load_prompt_template(SUMMARIZER_PROMPT_NAME)
summarizer_chain = prompt_template | llm_client


def summarize_transcript(parsed_transcript: list[TurnEntry], label_map: dict, **params) -> str:
    """
    Summarize a transcript from a transcript directory.
    
    Args:
        parsed_transcript (list[TurnEntry]): The parsed transcript.
        label_map (dict): The Speaker-to-Name label map.
        **params: Additional parameters to pass to the summarizer chain.
    Returns:
        str: The summarized transcript.
    """
    formatted_transcript = format_transcript(parsed_transcript, label_map)
    result = summarizer_chain.invoke(params | {"transcript": formatted_transcript})
    return result.content