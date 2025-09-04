import os
import requests
from dotenv import load_dotenv

# Load environment variables from the .env file in the parent directory
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# Retrieve the NewsAPI key from environment variables
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def fetch_top_headlines(country='us', category='technology'):
    """
    Fetches top news headlines from the NewsAPI for a given country and category.
    """
    # Construct the API request URL
    url = (f'https://newsapi.org/v2/top-headlines?'
           f'country={country}&'
           f'category={category}&'
           f'apiKey={NEWS_API_KEY}')

    try:
        # Make the GET request to the API
        response = requests.get(url)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()
        # Parse the JSON response
        data = response.json()
        # Return the list of articles
        return data.get('articles', [])
    except requests.exceptions.RequestException as e:
        # Handle network errors or invalid API key issues
        print(f"Error fetching news: {e}")
        return None
    except Exception as e:
        # Handle other potential errors
        print(f"An unexpected error occurred: {e}")
        return None

# This block allows you to test this file directly
if __name__ == "__main__":
    articles = fetch_top_headlines()
    if articles:
        for article in articles[:3]: # Print first 3 articles
            print(f"- {article['title']} → {article['url']}")