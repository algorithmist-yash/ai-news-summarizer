# Import functions from your other source files
# The local model in 'summarizer.py' will be loaded as soon as this line is executed.
from fetch_news import fetch_top_headlines
from summarizer import summarize_text

def main():
    """
    The main function to run the AI News Summarizer application.
    """
    # --- CHOOSE YOUR SUMMARIZATION ENGINE ---
    # Change this to 'openai' to use the OpenAI API instead.
    SUMMARY_ENGINE = 'local' 

    print(f"Fetching top headlines using '{SUMMARY_ENGINE}' summarizer...\n")
    
    # 1. Fetch the articles
    articles = fetch_top_headlines(category='technology')
    
    if not articles:
        print("Could not retrieve articles. Exiting.")
        return

    # 2. Loop through each article, summarize it, and print the result
    for article in articles:
        title = article.get('title', 'No Title')
        content = article.get('content') or article.get('description', '')

        # Skip articles with no content to summarize
        if not content or len(content) < 100: # Also skip very short content
            continue
            
        print(f"--- \n📰 Headline: {title}")
        
        # 3. Summarize the content using the chosen engine
        print("⏳ Generating summary...")
        summary = summarize_text(content, engine=SUMMARY_ENGINE)
        
        print(f"📝 Summary: {summary}\n")

# This ensures the main function runs when the script is executed
if __name__ == "__main__":
    main()