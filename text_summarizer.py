from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer

# Function to summarize text
def summarize_text(text, sentence_count=3):
    # Parse the text
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LexRankSummarizer()
    summary = summarizer(parser.document, sentence_count)
    
    # Join summarized sentences
    return " ".join([str(sentence) for sentence in summary])

if __name__ == "__main__":
    # Example text
    text = """
    Natural Language Processing (NLP) is a sub-field of artificial intelligence (AI) 
    that focuses on enabling computers to understand, interpret, and generate human language. 
    NLP combines computational linguistics—rule-based modeling of human language—with 
    statistical, machine learning, and deep learning models. These technologies 
    enable computers to process human language in the form of text or speech and 
    to 'understand' its full meaning, including the speaker’s or writer’s intent and sentiment.
    NLP powers many real-world applications like chatbots, translation services, 
    and voice assistants such as Siri and Alexa.
    """
    
    print("\nOriginal Text:\n", text)
    print("\nSummary:\n", summarize_text(text, 2))
