

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-311fa829cc6946168ff7696e2f370bc4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE1ODgwODQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjZWVjLWJjMDEtN2VmOC1hMzhjLTcyZjQ3OTdiNzE4YiJdfSwicnciOnsibnMiOlsiMDE5ZWNlZWMtYmMwMS03ZWY4LWEzOGMtNzJmNDc5N2I3MThiIl19fSwicmlkIjoiNTNhNDJhMTEtZDhiNC00Yjc2LWE3M2EtY2Y0OGU4MTU1NTdkIn0.5USipufleUmppocGKf2xbP3a0G3AzW6FcTBxtiuSjVtZ4rqSCi2y_mMBiWFUYJNR-xBZq3-bLSJ3rRMrZnMDDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

