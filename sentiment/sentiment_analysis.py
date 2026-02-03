from transformers import pipeline

from utils.config_loader import load_config
from transcript_parser.models import TurnEntry

config = load_config()
SENTIMENT_MODEL = config['sentiment_analyzer']['sentiment_model']
SPAN_MODEL = config['sentiment_analyzer']['span_model']

sentiment_classifier = pipeline("sentiment-analysis", model=SENTIMENT_MODEL, batch_size=8)
span_extractor = pipeline("question-answering", model=SPAN_MODEL, batch_size=8)


def _get_sentiment_span(text, sentiment_label):
    """
    Get the sentiment span from a text and a sentiment label.

    Args:
        text (str): The text to get the sentiment span from.
        sentiment_label (str): The sentiment label to extract the span from.

    Returns:
        str: The sentiment span.
    """
    question = f"Extract the '{sentiment_label}' sentiment span from the following context"
    span = span_extractor(question=question, context=text)
    return span['answer']


def sentiment_analysis(parsed_transcript: list[TurnEntry]):
    """
    Perform sentiment analysis on a parsed transcript.

    Args:
        parsed_transcript (list[TurnEntry]): A list of parsed transcript turns.
    """
    texts = [turn.text for turn in parsed_transcript]
    sentiment_results = sentiment_classifier(texts)
    for turn, sentiment in zip(parsed_transcript, sentiment_results):
        turn.sentiment_label = sentiment['label']
        turn.sentiment_score = sentiment['score']
        turn.sentiment_span = _get_sentiment_span(turn.text, turn.sentiment_label)