from config.database import Base, engine
from services import importer, exporter, analyzer
from services.analyzer import log_unread_articles, log_flagged_articles, filter_articles_by_tag

print("Connected to DB successfully")

def main():
    # Create DB tables
    Base.metadata.create_all(bind=engine)


#Reads articles.json file.....Converts tags (list) into a comma-separated string.....
# Inserts each article into the database.......Commits all changes.
# Import articles
    importer.import_articles("data/articles.json")

# Fetches the latest 10 articles sorted by time (newest first)......
# Writes only Title, Author, and Source to a CSV file.
# Export CSV
    exporter.export_top_headlines_csv("data/top_headlines.csv")

# Loads all articles into a pandas DataFrame......Counts how many articles contain the word "election" (case-insensitive) in the body.
# Keyword Analysis
    print("Keyword Frequency ('election'):", analyzer.keyword_frequency("election"))

# Shows how many articles came from each news source (e.g., BBC, CNN).
# Source Stats
    print("Source-wise Stats:\n", analyzer.source_stats())

# Groups articles by date (ignoring time).......Counts how many articles were published on each day.
# Temporal Trend
    print("Temporal Distribution:\n", analyzer.temporal_distribution())

# articles where read_status == False.....Saves title, source, and timestamp of those unread articles to a text file: data/unread.txt.
    log_unread_articles()

    # Log flagged articles by keyword
    log_flagged_articles("earthquake")  

    tag = input("Enter a tag to filter articles: ")
    filtered_df = filter_articles_by_tag(tag)
    
    if filtered_df.empty:
        print("No articles found for this tag.")
    else:
        print(f"\nArticles with tag '{tag}':")
        for _, row in filtered_df.iterrows():
            print(f"\nTitle: {row['title']}")
            print(f"Author: {row['author']}")
            print(f"Tags: {row['tags']}")
            print(f"Source: {row['source']}")
            print(f"Timestamp: {row['timestamp']}")
            print(f"Body: {row['body'][:100]}...")  

if __name__ == "__main__":
    main()
