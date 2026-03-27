# model/sentiment.py

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

# Initialize VADER
analyzer = SentimentIntensityAnalyzer()

# def analyze_sentiment(text):
#     """
#     Takes a text string and returns
#     sentiment and basic emotion
#     """

#     # Step 1 - Get VADER scores
#     scores = analyzer.polarity_scores(text)
#     compound = scores['compound']

#     # Step 2 - Determine sentiment label
#     if compound >= 0.05:
#         sentiment = "Positive"
#     elif compound <= -0.05:
#         sentiment = "Negative"
#     else:
#         sentiment = "Neutral"

#     # Step 3 - Get emotion using TextBlob
#     blob = TextBlob(text)
#     polarity = blob.sentiment.polarity        # -1 to 1
#     subjectivity = blob.sentiment.subjectivity  # 0 to 1

#     # Step 4 - Determine basic emotion
#     if polarity > 0.5:
#         emotion = "Happy 😊"
#     elif polarity > 0.0:
#         emotion = "Calm 😌"
#     elif polarity == 0.0:
#         emotion = "Neutral 😐"
#     elif polarity > -0.5:
#         emotion = "Sad 😢"
#     else:
#         emotion = "Angry 😠"

#     # Step 5 - Compile results
#     if not text.strip():
#         return {'sentiment': 'Neutral', 'emotion': 'Neutral 😐', 
#                 'compound': 0.0, 'polarity': 0.0, 'subjectivity': 0.0,
#                 'error': 'Empty input'}

#     result = {
#         'sentiment': sentiment,
#         'emotion': emotion,
#         'compound': round(compound, 4),
#         'polarity': round(polarity, 4),
#         'subjectivity': round(subjectivity, 4)
#     }
    
#     return result


def analyze_sentiment(text):
    """
    Takes a text string and returns
    sentiment and basic emotion
    """

    # Step 1 - Check for empty input FIRST
    if not text or not text.strip():
        return {
            'text': text,
            'sentiment': 'Neutral',
            'emotion': 'Neutral 😐',
            'compound': 0.0,
            'polarity': 0.0,
            'subjectivity': 0.0,
            'error': 'Empty input'
        }

    # Step 2 - Get VADER scores
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']

    # Step 3 - Determine sentiment label
    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    # Step 4 - Get emotion using TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity        # -1 to 1
    subjectivity = blob.sentiment.subjectivity  # 0 to 1

    # Step 5 - Determine basic emotion
    if polarity > 0.5:
        emotion = "Happy 😊"
    elif polarity > 0.0:
        emotion = "Calm 😌"
    elif polarity == 0.0:
        emotion = "Neutral 😐"
    elif polarity > -0.5:
        emotion = "Sad 😢"
    else:
        emotion = "Angry 😠"

    # Step 6 - Return everything including text
    return {
        'text': text,
        'sentiment': sentiment,
        'emotion': emotion,
        'compound': round(compound, 4),
        'polarity': round(polarity, 4),
        'subjectivity': round(subjectivity, 4)
    }

# add this at the top
import pandas as pd

def analyze_csv(file_path):
    """
    Reads a CSV file and analyzes
    sentiment of each row
    """
    # Step 1 - Read CSV file
    df = pd.read_csv(file_path)

    # Step 2 - Find the text column
    # We look for common column names
    text_column = None
    possible_columns = ['review', 'text', 'comment', 
                        'feedback', 'description']
    
    for col in possible_columns:
        if col in df.columns.str.lower():
            text_column = col
            break

    # Step 3 - If no matching column found
    # just use the first column
    if text_column is None:
        text_column = df.columns[0]

    # Step 4 - Clean the data
    # remove empty rows
    df = df.dropna(subset=[text_column])

    # Step 5 - Analyze each review one by one
    results = []
    for text in df[text_column]:
        result = analyze_sentiment(str(text))
        results.append(result)

    return results


def analyze_pdf(file_path):
    """
    Reads a PDF file and analyzes
    sentiment of each paragraph
    """
    import fitz  # PyMuPDF for PDF reading (lazy import)
    # Step 1 - Open PDF file
    doc = fitz.open(file_path)

    # Step 2 - Extract all text
    full_text = ""
    for page in doc:
        full_text += page.get_text()

    # Step 3 - Split into paragraphs
    paragraphs = [p.strip() for p in 
                  full_text.split('\n') 
                  if len(p.strip()) > 20]

    # Step 4 - Analyze each paragraph
    results = []
    for paragraph in paragraphs:
        result = analyze_sentiment(paragraph)
        results.append(result)

    return results


def analyze_plain_text(text):
    """
    Analyzes a single plain text input
    """
    return analyze_sentiment(text)