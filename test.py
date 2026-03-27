# test.py

from model.sentiment import analyze_sentiment

# Test 1 - Positive
result1 = analyze_sentiment("This product is absolutely amazing, I love it!")
#print("Test 1:", result1)

# Test 2 - Negative
result2 = analyze_sentiment("This is the worst experience I have ever had!")
#print("Test 2:", result2)

# Test 3 - Neutral
result3 = analyze_sentiment("The package arrived today.")
print("Test 3:", result3)

# Test 4 - Your own sentence
result4 = analyze_sentiment("I am so angry, nothing works properly!")
#print("Test 4:", result4)

from model.sentiment import analyze_csv

results = analyze_csv('test_reviews.csv')
for r in results:
    print(f"Text: {str(list(r.values())[0])[:30]}...")
    print(f"Sentiment: {r['sentiment']}")
    print(f"Emotion: {r['emotion']}")
    print("---")

# test CSV analysis
# from model.sentiment import analyze_csv

# results = analyze_csv('test_reviews.csv')
# for r in results:
#     print(r)
#     print("---")

# from model.sentiment import analyze_sentiment
# result = analyze_sentiment("This is amazing!")
# print(result.keys())