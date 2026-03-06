

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-aa5787e13ec947e9a74640cc8d6e43ce-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg4MTU3NzUsInAiOnsicm9hIjp7Im5zIjpbIjEyMThmODg1LWJiZDgtNGM1ZC05MGM0LTI3YjE5YTNlNzRjYSJdfSwicnciOnsibnMiOlsiMTIxOGY4ODUtYmJkOC00YzVkLTkwYzQtMjdiMTlhM2U3NGNhIl19fSwicmlkIjoiMzMwZjlkYTEtNTAwNS00Njc3LTgwYTUtNDZmMWUxYjMxZTMxIn0.xw5ipJDyxhUYkaOCRR1wMbk-E_AyaHmhi_IbR2xrLs60xj3GGgfRFC60npUdSElmPGgzkyBw4FJXYNm9PsD-CQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

