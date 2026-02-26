

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c3c4811490574476a3f9fa5a89fbf5b1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIxMDA5NTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWM5OTcyLTlmMDEtNzZiZC1iNThkLTE0MzA1MmYzMjFlMSJdfSwicnciOnsibnMiOlsiMDE5Yzk5NzItOWYwMS03NmJkLWI1OGQtMTQzMDUyZjMyMWUxIl19fSwicmlkIjoiMzZhZTNhMjAtMWU0OC00NDg4LThkMjEtYzViMTdjZDU1MTI2In0.HgpTBiTu6IRhfNJ2yYflGN9Jwv_Z4Dy9k26SltYVq9nfXHTvUy-Lspw1RN8AxSWe6hIaeXtHVzmZXxu0n5QxAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

