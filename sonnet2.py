f=open("sonnet2.txt", "r")
text=f.read()
#print(text)
f.close()
import string
text=text.lower()
text1=str.maketrans("","",string.punctuation)
text=text.translate(text1)
#print(text)
words=text.split()
#print(words)
positive_words=["beauty","youth","proud","livery","treasure","praise","fair","warm","deserved","new"]
negative_words = ["old", "cold", "trenches", "tattered", "shame", "weed","winters","weed","small","tattered","dig","thriftless","sunken","blood","sunken"]
neutral_words = ["field", "gazed", "asked", "days", "eyes", "answer", "count"]
pos = 0
neg = 0
neu = 0

for word in words:
    if word in positive_words:
        pos += 1
    elif word in negative_words:
        neg += 1
    else:
        neu += 1

print("Positive:", pos)
print("Negative:", neg)
print("Neutral:", neu)

if pos > neg:
    print("Sentiment: Positive")
elif neg > pos:
    print("Sentiment: Negative")
else:
    print("Sentiment: Neutral")

import matplotlib.pyplot as plt

labels = ["Positive", "Negative", "Neutral"]
values = [pos, neg, neu]
plt.bar(labels, values,color=['green', 'red', 'blue'])
plt.title("Sentiment Analysis of Sonnet 2")
plt.xlabel("Sentiment Type")
plt.ylabel("Count")

plt.show()