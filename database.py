

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b2ce08afdd1649b69a2629a74ad91812-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzczODk2MTIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRkNGFkLTI1MDEtNzJlNy04YmQ5LTVjNmFiMmFjYmE3NiJdfSwicnciOnsibnMiOlsiMDE5ZGQ0YWQtMjUwMS03MmU3LThiZDktNWM2YWIyYWNiYTc2Il19fSwicmlkIjoiMDY0MzkxZTUtMThiNi00ZWY5LWI5MjUtM2E4MWE5MjI4NDk4In0.xbeMkBauepOj9obxfMZFRyyVvYUpXfnLeP4cGXd41iJdOyZiEzzyrRxQURkGPfCanRCXeinje1ffIpACreV3BA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

