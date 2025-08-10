import csv
import os
from config.database import SessionLocal
from models.article import Article

def export_top_headlines_csv(file_path, limit=10):
    session = SessionLocal()
    try:
        articles = session.query(Article).order_by(Article.timestamp.desc()).limit(limit).all()
        with open(file_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Title', 'Author', 'Source'])
            for art in articles:
                writer.writerow([art.title, art.author, art.source])
        print("Top headlines exported.")
    except Exception as e:
        print(f"Export failed: {e}")
    finally:
        session.close()
