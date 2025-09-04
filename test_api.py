from fetch_news import fetch_headlines

if __name__ == "__main__":
    print("Testing NewsAPI fetch...\n")
    headlines = fetch_headlines(country="us", category="business", limit=3)
    
    if headlines:
        print("Success! Top headlines:")
        for h in headlines:
            print(f"- {h['title']} ({h['source']}) → {h['url']}")
    else:
        print("No headlines found.")
