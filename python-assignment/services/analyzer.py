import pandas as pd
from config.database import SessionLocal
from models.article import Article
from collections import Counter
from datetime import datetime

def load_articles_df():
    session = SessionLocal()
    try:
        articles = session.query(Article).all()
        data = [vars(a) for a in articles]
        for row in data:
            row.pop('_sa_instance_state', None)
        return pd.DataFrame(data)
    finally:
        session.close()

def keyword_frequency(keyword):
    df = load_articles_df()
    return df['body'].str.contains(keyword, case=False).sum()

def source_stats():
    df = load_articles_df()
    return df['source'].value_counts()

def temporal_distribution():
    df = load_articles_df()
    df['date'] = pd.to_datetime(df['timestamp']).dt.date
    return df['date'].value_counts().sort_index()

def log_unread_articles():
    session = SessionLocal()
    try:
        unread_articles = session.query(Article).filter(Article.read_status == False).all()
        with open("data/unread.txt", "w", encoding="utf-8") as f:
            for article in unread_articles:
                f.write(f"{article.title} - {article.source} - {article.timestamp}\n")
    finally:
        session.close()



def log_flagged_articles(keyword="alert"):
    df = load_articles_df()
    flagged_df = df[df['body'].str.contains(keyword, case=False, na=False)]
    with open("flagged.txt", "w", encoding='utf-8') as f:
        for _, row in flagged_df.iterrows():
            f.write(f"{row['id']} | {row['title']} | {row['timestamp']}\n")



def filter_articles_by_tag(tag):
    df = load_articles_df()
    df = df[df['tags'].apply(lambda tags: tag.lower() in [t.lower() for t in tags] if isinstance(tags, list) else False)]
    return df

