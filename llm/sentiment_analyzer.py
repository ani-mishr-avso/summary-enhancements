from transcript_parser.parser import format_transcript
from utils.config_loader import load_config
from utils.llm_client_loader import load_llm_client
from utils.prompt_loader import load_prompt_template


config = load_config()
SENTIMENT_ANALYZER_PROMPT_NAME = config['sentiment_analyzer']['prompt_name']
llm_client = load_llm_client('sentiment_analyzer')

prompt_template = load_prompt_template(SENTIMENT_ANALYZER_PROMPT_NAME)
sentiment_analyzer_chain = prompt_template | llm_client


def analyze_sentiment(parsed_transcript: list[dict], label_map: dict[str, str]) -> str:
    """
    Analyze the sentiment of a transcript.
    
    Args:
        parsed_transcript (list[dict]): The parsed transcript.
        label_map (dict): The Speaker-to-Name label map.
    Returns:
        str: The analyzed sentiment.
    """
    formatted_transcript = format_transcript(parsed_transcript, label_map)
    result = sentiment_analyzer_chain.invoke({"transcript": formatted_transcript})
    return result.content