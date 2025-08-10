# import json
# from models.article import Article
# from config.database import SessionLocal
# from services.logger import log_error

# def import_articles(json_file):
#     session = SessionLocal()
#     try:
#         with open(json_file, 'r') as f:
#             data = json.load(f)
#         for entry in data:
#             # Convert tags list to comma-separated string
#             if isinstance(entry.get("tags"), list):
#                 entry["tags"] = ",".join(entry["tags"])
#             article = Article(**entry)
#             session.add(article)
#         session.commit()
#         print("Articles imported successfully.")
#     except Exception as e:
#         log_error(f"Import failed: {e}")
#         session.rollback()
#     finally:
#         session.close()



import json
from models.article import Article
from config.database import SessionLocal
from services.logger import log_error

def import_articles(json_file):
    session = SessionLocal()
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        for entry in data:
            # ✅ Ensure tags is a list (skip string conversion)
            if isinstance(entry.get("tags"), str):
                entry["tags"] = [tag.strip() for tag in entry["tags"].split(",")]
            article = Article(**entry)
            session.add(article)
        session.commit()
        print("Articles imported successfully.")
    except Exception as e:
        log_error(f"Import failed: {e}")
        session.rollback()
    finally:
        session.close()
