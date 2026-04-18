import pandas as pd
from textblob import TextBlob

try:
    pf = pd.read.csv("imbp_top_1000.csv")
except FileNotFoundError:
    print("Error: File Not Found")
    exit()

genres = sorted({g.strip() for row in df("Genre").dropna for g in row.split(",")})

def recommanded(genre=None, mood=None, rating=None, n=5):
    data = df
    
    if genre:
        data = data[data["Genre"].str.contains(genre, case=False, na=False)]
    if rating:
        data = data[data["IMDP_Rating"]>= rating]

    results = []

    for _, row in data.iterrows():
        Overview = row.get("Overview")
        if pd.isna(overview):
            continue
    
    polarity = TextBlob(overview).sentiment.polarity

    if mood and polarity < 0:
        continue

    results.append((row["Series Title"], polarity ))

    if len(results) == n:
        break

    return results

print("Movie recommander \n")

name = input("Enter your name: ")
print(f"Hello {name}!\n")

print("Available genres: ")
for g in genres:
    print("-",g)

genre = input("\n input genre: ")
mood  = input("\nHow are you feeling today? \n")
raiting = float(raiting.input) if raiting_input else None

recs = recommanded(genre,mood,raiting)

print("\n Recommended Movies:")
if recs:
    for i, (title, pole) in enumerate(recs, 1):
        print(f"{i}. {title} (sentiment: {pol:.2f})")
    
else:
    print("No Movies Found")
    

