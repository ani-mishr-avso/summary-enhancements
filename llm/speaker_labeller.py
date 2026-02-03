from transcript_parser.parser import format_transcript
from utils.config_loader import load_config
from utils.llm_client_loader import load_llm_client
from utils.prompt_loader import load_prompt_template


config = load_config()
SPEAKER_LABELLER_PROMPT_NAME = config['speaker_labeller']['prompt_name']
llm_client = load_llm_client('speaker_labeller')

prompt_template = load_prompt_template(SPEAKER_LABELLER_PROMPT_NAME)
speaker_labeller_chain = prompt_template | llm_client

def label_speakers(transcript_path: str) -> str:
    """
    Label speakers in a transcript from a JSON file.
    
    Args:
        transcript_path (str): The path to the JSON file.

    Returns:
        str: The labeled transcript.
    """
    formatted_transcript = format_transcript(transcript_path)    
    result = speaker_labeller_chain.invoke({"transcript": formatted_transcript})
    return result.content