from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def analyse(text):
    sia = SentimentIntensityAnalyzer()
    sentiment_score = sia.polarity_scores(text)

    if sentiment_score['compound'] >= 0.05:
        sentiment = 'positive'
    elif sentiment_score['compound'] <= -0.05:
        sentiment = 'negative'
    else:
        sentiment = 'neutral'

    return sentiment, sentiment_score

text = "I love this product! It's amazing."
result, score = analyse(text)

print(f"Sentiment: {result}")
print(f"Sentiment Score: {score}")
