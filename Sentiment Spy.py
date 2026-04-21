from textblob import TextBlob

text=input("enter how do you feel today??")
blob=TextBlob(text)
sentiment=blob.sentiment

print("polarity", sentiment.polarity)

if sentiment.polarity>0:
    print("positive")
elif sentiment.polarity<0:
    print("Negative")
else:
    print("Neutral")