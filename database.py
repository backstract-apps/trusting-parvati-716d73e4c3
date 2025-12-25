

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-798d59ce9e80455c9575dd0002dd5666-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NTg1NzYsInAiOnsicm9hIjp7Im5zIjpbImVlZDA4NmY4LWE3OTctNGY3OS1iODNmLTFiNmVkYjFiNzliZCJdfSwicnciOnsibnMiOlsiZWVkMDg2ZjgtYTc5Ny00Zjc5LWI4M2YtMWI2ZWRiMWI3OWJkIl19fSwicmlkIjoiNWU2YjY4YWMtOGViNC00YTZkLWI3ODItODdhMzcyMWQyZWQ1In0.jhHuucQZURpMUN5RY-qZpG_c9fFmhL28W1EIvvbWmjC4V2qVlZDNJqR_0ERv1sBFeg57pueOTr-RmjLZZopXBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

